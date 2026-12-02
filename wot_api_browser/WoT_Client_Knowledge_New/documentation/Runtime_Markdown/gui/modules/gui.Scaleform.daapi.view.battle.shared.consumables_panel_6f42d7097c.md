# gui.Scaleform.daapi.view.battle.shared.consumables_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.consumables_panel
- **Objects:** 255
- **Updated:** 2026-12-02 11:00:44

## Objects

### gui.Scaleform.daapi.view.battle.shared.consumables_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "ANIMATION_TYPES", 
    "ActiveAmmoMode", 
    "BigWorld", 
    "COMMAND_AMMO_CHOICE_MASK", 
    "CONSUMABLES_PANEL_SETTINGS", 
    "CROSSHAIR_VIEW_ID", 
    "CallbackDelayer", 
    "CommandMapping", 
    "ConsumablesPanel", 
    "ConsumablesPanelMeta", 
    "DEVICE_STATE_DESTROYED", 
    "EMPTY_EQUIPMENT_TOOLTIP", 
    "EQUIPMENT_STAGES", 
    "EVENT_BUS_SCOPE", 
    "FEEDBACK_EVENT_ID", 
    "GUI_SETTINGS", 
    "GameEvent", 
    "IAmmoListener", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "IgnoreEntitySelection", 
    "NO_AMMO_ICON", 
    "NeedEntitySelection", 
    "PythonTimer", 
    "R", 
    "R_AMMO_ICON", 
    "SharedCooldownConsumableConfigReader", 
    "ShellMode", 
    "TANKMEN_ROLES_ORDER_DICT", 
    "TOOLTIPS_CONSTANTS", 
    "TOOLTIP_FORMAT", 
    "TOOLTIP_NO_BODY_FORMAT", 
    "TYPE_CHECKING", 
    "VEHICLE_DEVICE_IN_COMPLEX_ITEM", 
    "VEHICLE_VIEW_STATE", 
    "_PythonReloadTicker", 
    "_isEquipmentAvailableToUse", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "forEach", 
    "g_eventBus", 
    "getScaleformKey", 
    "getShellTooltipsParamBuilder", 
    "listitems", 
    "logging", 
    "lrange", 
    "math", 
    "partial", 
    "text_styles", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ANIMATION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CENTER_COUNTER", 
    "DARK_COLOR_TRANSFORM", 
    "FILL_PARTIALLY", 
    "GREEN_GLOW_HIDE", 
    "GREEN_GLOW_SHOW", 
    "MOVE_GREEN_BAR_DOWN", 
    "MOVE_GREEN_BAR_UP", 
    "MOVE_ORANGE_BAR_DOWN", 
    "MOVE_ORANGE_BAR_UP", 
    "NONE", 
    "SHOW_COUNTER_GREEN", 
    "SHOW_COUNTER_ORANGE", 
    "TIMER_INVISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ActiveAmmoMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DEFAULT_SHELLS", 
    "MODIFIED_SHELLS", 
    "NOT_DEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ActiveAmmoMode._member_type_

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
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ActiveAmmoMode"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.COMMAND_AMMO_CHOICE_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CMD_AMMO_CHOICE_{0:d}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.CONSUMABLES_PANEL_SETTINGS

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

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.CROSSHAIR_VIEW_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer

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

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel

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

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__clearEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__genNextIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, full, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__getKeysGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleBWKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onDebuffStarted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onShellsCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, _, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__resetStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__startReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIndex, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__startReloadDelayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIndex, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._R_ARTEFACT_ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._addEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._addOptionalDeviceSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, optDeviceInBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._addShellSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, intCD, descriptor, quantity, gunSettings, isInfinite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._buildEquipmentSlotTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._canApplyingGlowEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._clearAllEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._genKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._generateEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getAmmoIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getEquipmentIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getEquipmentIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getEquipmentIdxByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getEquipmentKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getOptionalDeviceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getPanelSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getToolTipEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._handleEquipmentPressed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._handleEquipmentPressedResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._hideEquipmentGlowCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._isAvatarEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._isEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._isIdxInKeysRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._makeShellTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor, gunSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onEquipmentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onEquipmentCooldownInPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, percent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onEquipmentCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, timeLeft, isBaseTime, isFlash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onEquipmentReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldIntCD, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onEquipmentsCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onGunReloadTimeSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShellCD, state, skipAutoLoader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onGunSettingsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onMappingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onNextShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onOptionalDeviceAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDeviceInBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onOptionalDeviceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDeviceInBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onShellsAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, descriptor, quantity, _, gunSettings, isInfinite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onShellsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, quantity, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onSlotBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onSlotWaited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._resetAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._resetCds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._resetDelayedReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._resetEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._resetEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._resetOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._setEquipmentKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, bwKey, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._showEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._updateActivatedSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._updateEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._updateEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._updateEquipmentSlotTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._updateOptionalDeviceSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, optDeviceInBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._updateShellSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel.handleAmmoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel.onClickedToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyCode, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel.onPanelHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel.onPanelShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "as_addEquipmentSlotS", 
    "as_addOptionalDeviceSlotS", 
    "as_addRespawnSlotS", 
    "as_addRoleSkillSlotS", 
    "as_addShellSlotS", 
    "as_handleAsObserverS", 
    "as_handleAsReplayS", 
    "as_hideGlowS", 
    "as_isVisibleS", 
    "as_resetS", 
    "as_setCoolDownPosAsPercentS", 
    "as_setCoolDownTimeS", 
    "as_setCoolDownTimeSnapshotS", 
    "as_setCurrentShellS", 
    "as_setEquipmentActivatedS", 
    "as_setGlowS", 
    "as_setItemQuantityInSlotS", 
    "as_setItemTimeQuantityInSlotS", 
    "as_setKeysToSlotsS", 
    "as_setNextShellS", 
    "as_setOptionalDeviceUsedS", 
    "as_setPanelSettingsS", 
    "as_setRespawnSlotQuantityS", 
    "as_setRespawnSlotStateS", 
    "as_setRoleSkillSlotCounterS", 
    "as_setRoleSkillSlotProgressS", 
    "as_setSPGShotResultS", 
    "as_setShellModeS", 
    "as_showEquipmentSlotsS", 
    "as_suppressNextShellBlinkS", 
    "as_updateTooltipS", 
    "onClickedToSlot", 
    "onPanelHidden", 
    "onPanelShown"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_addEquipmentSlotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, tooltipText, animation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_addOptionalDeviceSlotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, timeRemaining, iconPath, tooltipText, isTooltipSpecial, intCD, isUsed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_addRespawnSlotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, keyCode, sfKeyCode, quantity, tooltipText, isTooltipSpecial, isAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_addRoleSkillSlotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, tooltipText, animation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_addShellSlotS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_handleAsObserverS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_handleAsReplayS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_hideGlowS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_isVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_resetS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setCoolDownPosAsPercentS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, percent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setCoolDownTimeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, duration, baseTime, startTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setCoolDownTimeSnapshotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, time, isBaseTime, isFlash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setCurrentShellS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setEquipmentActivatedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, isActivated)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setGlowS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, glowID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setItemQuantityInSlotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setItemTimeQuantityInSlotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, quantity, timeRemaining, maxTime, animation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setKeysToSlotsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setNextShellS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setOptionalDeviceUsedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, isUsed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setPanelSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setRespawnSlotQuantityS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setRespawnSlotStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, isAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setRoleSkillSlotCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setRoleSkillSlotProgressS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setSPGShotResultS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIdx, shotResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setShellModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIdx, shellMode, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_showEquipmentSlotsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_suppressNextShellBlinkS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, suppress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_updateTooltipS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, tooltipStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.onClickedToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyCode, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.onPanelHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.onPanelShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.DEVICE_STATE_DESTROYED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

destroyed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.EQUIPMENT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.FEEDBACK_EVENT_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "handleAmmoKey", 
    "isActive", 
    "setCurrentShellCD", 
    "setNextShellCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener.handleAmmoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener.setCurrentShellCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener.setNextShellCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext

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

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.IgnoreEntitySelection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.NO_AMMO_ICON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

NO_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.NeedEntitySelection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_setViewSnapshot", 
    "_startTick", 
    "_stopTick", 
    "_tick", 
    "_timeInterval", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer._tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.R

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

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.R_AMMO_ICON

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

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SHARED_COOLDOWN_CONSUMABLE_SLOTS", 
    "_readCooldownFactors", 
    "initSharedCooldownConsumableSlots", 
    "readSharedCooldownConsumableConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader._readCooldownFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader.initSharedCooldownConsumableSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader.readSharedCooldownConsumableConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ShellMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BUSTLE_FEED", 
    "LOW_CHARGE_SHOT", 
    "NOT_DEFINED", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.ShellMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ShellMode"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.TOOLTIP_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{{HEADER}}{0:>s}{{/HEADER}}
/{{BODY}}{1:>s}{{/BODY}}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.TOOLTIP_NO_BODY_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{{HEADER}}{0:>s}{{/HEADER}}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_hideView", 
    "_setViewSnapshot", 
    "_showView", 
    "startAnimation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker._hideView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker._showView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBubble)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker.startAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, actualTime, baseTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker"
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel._isEquipmentAvailableToUse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eq)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.consumables_panel._logger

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

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.forEach

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function, sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.getScaleformKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bigworldKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.getShellTooltipsParamBuilder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellMode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.consumables_panel.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.consumables_panel.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **INHERITS** -> gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__resetStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getEquipmentKeyHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getEquipmentIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onShellsCleared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._buildEquipmentSlotTooltipText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getAmmoIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._updateEquipmentSlotTooltipText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._hideEquipmentGlowCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel.onPanelHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getEquipmentIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._resetDelayedReload (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onSlotBlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onOptionalDeviceAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._genKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._canApplyingGlowEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._handleEquipmentPressedResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._addShellSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__startReloadDelayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._updateEquipmentGlow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._resetOptDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onShellsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._resetEquipments (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._resetCds (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel.handleAmmoKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__clearEquipmentGlow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._makeShellTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._setEquipmentKeyHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onEquipmentCooldownTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillEquipments (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onSlotWaited (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onNextShellChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getEquipmentIdxByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getOptionalDeviceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getPanelSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onEquipmentReset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._resetEquipmentSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onShellsAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._addOptionalDeviceSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._handleEquipmentPressed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._addEquipmentSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._getToolTipEquipmentSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onMappingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._updateEquipmentSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._R_ARTEFACT_ICON (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__getKeysGenerator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._clearAllEquipmentGlow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._isAvatarEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onGunReloadTimeSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onOptionalDeviceUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onEquipmentsCleared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onGunSettingsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._showEquipmentGlow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__genNextIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onEquipmentAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel.onPanelShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onDebuffStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._generateEquipmentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel.onClickedToSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onEquipmentCooldownInPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._isIdxInKeysRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel.isActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__startReload (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._isEquipmentSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onEquipmentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._resetAmmo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleBWKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._updateShellSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._updateOptionalDeviceSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._updateActivatedSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._onCurrentShellChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel._reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.CONSUMABLES_PANEL_SETTINGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.EQUIPMENT_STAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.PythonTimer._tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.NeedEntitySelection - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ShellMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ShellMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ShellMode._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IgnoreEntitySelection - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ANIMATION_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.CROSSHAIR_VIEW_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ActiveAmmoMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ActiveAmmoMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ActiveAmmoMode._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener.setNextShellCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener.setCurrentShellCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener.handleAmmoKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.IAmmoListener.isActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setRespawnSlotQuantityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setRoleSkillSlotCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setCoolDownTimeSnapshotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setPanelSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_addRespawnSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setOptionalDeviceUsedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_updateTooltipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setEquipmentActivatedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setNextShellS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setKeysToSlotsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setSPGShotResultS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_addRoleSkillSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.onPanelHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setItemQuantityInSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_handleAsReplayS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setRoleSkillSlotProgressS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setGlowS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_addEquipmentSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_addShellSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setCoolDownPosAsPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_resetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_showEquipmentSlotsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.onPanelShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.onClickedToSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_isVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_suppressNextShellBlinkS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setShellModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_handleAsObserverS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_hideGlowS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setCurrentShellS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setRespawnSlotStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_addOptionalDeviceSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setCoolDownTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanelMeta.as_setItemTimeQuantityInSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader._readCooldownFactors (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader.initSharedCooldownConsumableSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.SharedCooldownConsumableConfigReader.readSharedCooldownConsumableConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker.startAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel._PythonReloadTicker._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel - **IMPORTS** -> math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)