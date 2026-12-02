# gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states
- **Objects:** 148
- **Updated:** 2026-12-02 11:01:15

## Objects

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "Anchor", 
    "AnchorState", 
    "Area", 
    "BaseState", 
    "CUSTOMIZATION_ALIASES", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "LockedState", 
    "PreviewState", 
    "REGIONS_SLOTS", 
    "RemoveState", 
    "SLOT_ASPECT_RATIO", 
    "SelectedEmptyState", 
    "SelectedFilledState", 
    "StateContext", 
    "UnselectedEmptyState", 
    "UnselectedFilledState", 
    "Vector3", 
    "_ANCHOR_SHIFT", 
    "_REGION_ANCHOR_SHIFT", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getAnchorShift", 
    "isItemsQuantityLimitReached", 
    "isSlotFilled", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_Anchor__anchorShift", 
    "_Anchor__ctx", 
    "_Anchor__direction", 
    "_Anchor__position", 
    "_Anchor__service", 
    "_Anchor__slotId", 
    "_Anchor__uid", 
    "changeState", 
    "destroy", 
    "direction", 
    "position", 
    "setShift", 
    "setup", 
    "shift", 
    "slotId", 
    "state", 
    "stateID", 
    "uid", 
    "updateState", 
    "updater"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.setShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.shift

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.slotId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.stateID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.uid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.updater

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ctx", 
    "_service", 
    "anchor", 
    "onHovered", 
    "onItemInstalled", 
    "onItemRemoved", 
    "onItemSelected", 
    "onItemUnselected", 
    "onLocked", 
    "onSelected", 
    "onUnhovered", 
    "onUnlocked", 
    "onUnselected", 
    "stateID", 
    "updater"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.anchor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemUnselected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onUnhovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onUnselected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.updater

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Area

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_context", 
    "changeState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.CUSTOMIZATION_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "ANCHOR_STATE_LOCKED", 
    "ANCHOR_STATE_PREVIEW", 
    "ANCHOR_STATE_REMOVED", 
    "ANCHOR_STATE_SELECTED_EMPTY", 
    "ANCHOR_STATE_SELECTED_FILLED", 
    "ANCHOR_STATE_UNSELECTED_EMPTY", 
    "ANCHOR_STATE_UNSELECTED_FILLED", 
    "ANCHOR_TYPE_NORMAL", 
    "ANCHOR_TYPE_REGION", 
    "ANCHOR_TYPE_SPECIFIC", 
    "COLOR_BTNS_GROUP", 
    "CONFIRM_CUSTOMIZATION_ITEM_DIALOG", 
    "CUSTOMIZATION_SEASON", 
    "CUSTOMIZATION_SEASON_", 
    "CUSTOMIZATION_SEASON_SUMMER", 
    "CUSTOMIZATION_SHEET_ACTION_APPLY_TO_ALL_PARTS", 
    "CUSTOMIZATION_SHEET_ACTION_APPLY_TO_ALL_SEASONS", 
    "CUSTOMIZATION_SHEET_ACTION_CLOSE", 
    "CUSTOMIZATION_SHEET_ACTION_COLOR_CHANGE", 
    "CUSTOMIZATION_SHEET_ACTION_EDIT", 
    "CUSTOMIZATION_SHEET_ACTION_EDIT_STYLE", 
    "CUSTOMIZATION_SHEET_ACTION_GET_BACK", 
    "CUSTOMIZATION_SHEET_ACTION_HORIZONZONTAL_MIRROR", 
    "CUSTOMIZATION_SHEET_ACTION_INFO", 
    "CUSTOMIZATION_SHEET_ACTION_MOVE", 
    "CUSTOMIZATION_SHEET_ACTION_REMOVE_FROM_ALL_PARTS", 
    "CUSTOMIZATION_SHEET_ACTION_REMOVE_ONE", 
    "CUSTOMIZATION_SHEET_ACTION_SCALE_CHANGE", 
    "CUSTOMIZATION_SHEET_ACTION_SWITCH_PROGRESSION_LVL", 
    "CUSTOMIZATION_SHEET_ACTION_VERTICAL_MIRROR", 
    "CUSTOMIZATION_SHEET_BTN_RENDERER_UI", 
    "CUSTOMIZATION_SHEET_RENT_CHECKBOX_CHANGE", 
    "CUSTOMIZATION_SHEET_SCALE_COLOR_RENDERER_UI", 
    "CUSTOMIZATION_SHEET_SWITCH_RENDERER_UI", 
    "INNER_ENTRY_POINT", 
    "INNER_ENTRY_POINT_STATS_TRACKER_ANIM", 
    "PROGRESSION_STYLES_STAGE_SWITCHER", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROJECTION_DECAL_FORMFACTOR_ANY", 
    "PROJECTION_DECAL_FORMFACTOR_RECT1X2", 
    "PROJECTION_DECAL_FORMFACTOR_RECT1X3", 
    "PROJECTION_DECAL_FORMFACTOR_RECT1X4", 
    "PROJECTION_DECAL_FORMFACTOR_RECT1X6", 
    "PROJECTION_DECAL_FORMFACTOR_SQUARE", 
    "SCALE_BTNS_GROUP", 
    "SOUND_CUST_CHOICE_NUMBER_DENIED", 
    "SOUND_CUST_HIGHLIGHT", 
    "SOUND_CUST_LOCK", 
    "SOUND_CUST_NEGATIVE", 
    "SOUND_RADIAL_BIG", 
    "SOUND_RADIAL_SMALL", 
    "SOUND_RADIAL_UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.LockedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onUnlocked", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.LockedState.onUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.LockedState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "onEnterState", 
    "onExitState", 
    "onItemInstalled", 
    "onItemUnselected", 
    "onUnhovered", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onItemInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onItemUnselected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onUnhovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "onItemRemoved", 
    "onItemUnselected", 
    "onUnhovered", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState.onItemRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState.onItemUnselected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState.onUnhovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onItemInstalled", 
    "onUnselected", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState.onItemInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState.onUnselected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "onEnterState", 
    "onExitState", 
    "onUnselected", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState.onUnselected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_state", 
    "changeState", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "onHovered", 
    "onItemInstalled", 
    "onLocked", 
    "onSelected", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onItemInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "onEnterState", 
    "onExitState", 
    "onHovered", 
    "onSelected", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states._REGION_ANCHOR_SHIFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states._logger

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

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.getAnchorShift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.isItemsQuantityLimitReached

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.isSlotFilled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState.onUnhovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState.onItemUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState.onItemRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.set (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.flatDistTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.distTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.pitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.distSqrTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.cross2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.scale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.angle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.setVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.yaw (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.getVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.isZero (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.lengthSquared (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.tuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.normalise (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.setPitchYaw (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.isReference (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.z (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.list (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.signedAngle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.flatDistSqrTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.length (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.y (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.x (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.dot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onItemInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.setShift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.uid (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.stateID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.updateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.slotId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.updater (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.position (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.shift (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.direction (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.state (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onExitState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onEnterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.updater (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onUnhovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.anchor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.CUSTOMIZATION_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onUnhovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onItemUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onExitState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onItemInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onEnterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState.onUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState.onEnterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState.onExitState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.LockedState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.LockedState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.LockedState.onUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState.onExitState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState.onEnterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState.onUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState.onItemInstalled (Runtime class dictionary)