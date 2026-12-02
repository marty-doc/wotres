# gui.impl.lobby.hangar.presenters.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.utils
- **Objects:** 163
- **Updated:** 2026-12-02 11:12:14

## Objects

### gui.impl.lobby.hangar.presenters.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACHIEVEMENTS_MENU_ITEM", 
    "BARRACKS_MENU_ITEM", 
    "CLANS_MENU_ITEM", 
    "CustomizationType", 
    "GUINode", 
    "ICustomizationService", 
    "ILobbyContext", 
    "MISSIONS_MENU_ITEM", 
    "MainMenuModel", 
    "MenuItemEntry", 
    "MenuItemModel", 
    "OrderedDict", 
    "PERSONAL_MISSIONS_MENU_ITEM", 
    "RANDOM_MENU_ITEMS", 
    "SHARED_MENU_ITEMS", 
    "SHOP_MENU_ITEM", 
    "STORAGE_MENU_ITEM", 
    "TECHTREE_MENU_ITEM", 
    "TOURNAMENT_MENU_ITEM", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "battle_selector_items", 
    "collectMenuItems", 
    "dependency", 
    "fillMenuItems", 
    "fillMenuSharedItems", 
    "findFirst", 
    "getMenuItems", 
    "getSharedMenuItems", 
    "isPersonalMissionsEnabled", 
    "isStrongholdsEnabled", 
    "isTournamentEnabled", 
    "namedtuple", 
    "navigateTo", 
    "partial", 
    "registerMenuItems", 
    "showBarracks", 
    "showMissions", 
    "showModeSelectorWindow", 
    "showPersonalMissionCampaignSelectorWindow", 
    "showServiceRecordWindow", 
    "showShop", 
    "showStorage", 
    "showTechTree", 
    "showTournaments", 
    "showViewByAlias", 
    "take3DStyles", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.GUINode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GUINode(id, state, unlockProps)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "state", 
    "unlockProps"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.utils.GUINode._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.GUINode"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.utils.GUINode._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GUINode object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.GUINode"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.utils.GUINode._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GUINode object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.GUINode"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.utils.GUINode.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.GUINode"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.utils.GUINode.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.GUINode"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.utils.GUINode.unlockProps

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.GUINode"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService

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

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, Graphics and Rendering

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, Graphics and Rendering

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ACHIEVEMENTS", 
    "BARRACKS", 
    "CLANS", 
    "MISSIONS", 
    "MODE_SELECTOR", 
    "PERSONAL_MISSIONS", 
    "REPLAYS", 
    "SHOP", 
    "STORAGE", 
    "TECHTREE", 
    "TOURNAMENT", 
    "_initialize", 
    "getClanEmblem", 
    "getHasTechTreeEvents", 
    "getMenuItems", 
    "getMenuItemsType", 
    "getModeId", 
    "getModeName", 
    "onNavigate", 
    "setClanEmblem", 
    "setHasTechTreeEvents", 
    "setMenuItems", 
    "setModeId", 
    "setModeName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel.getClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel.getHasTechTreeEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel.getMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel.getMenuItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel.getModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel.getModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel.setClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel.setHasTechTreeEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel.setMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel.setModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MainMenuModel.setModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MainMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MenuItemEntry(handler, showCondition, enabledCondition)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "enabledCondition", 
    "handler", 
    "showCondition"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MenuItemEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MenuItemEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemEntry.enabledCondition

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemEntry.handler

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemEntry.showCondition

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "_initialize", 
    "getName", 
    "getNotificationType", 
    "getState", 
    "notification", 
    "setName", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemModel.getNotificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### gui.impl.lobby.hangar.presenters.utils.MenuItemModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemModel.notification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### gui.impl.lobby.hangar.presenters.utils.MenuItemModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.MenuItemModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.MenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.utils.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.RANDOM_MENU_ITEMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.SHARED_MENU_ITEMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.collectMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hangarMode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.fillMenuItems

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.fillMenuSharedItems

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.getMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.getSharedMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.isPersonalMissionsEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.isStrongholdsEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.isTournamentEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.navigateTo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.partial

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.registerMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hangarMode, menuItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.showBarracks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (location=, nationID=, tankType=, role=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.showMissions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tab=, missionID=, groupID=, marathonPrefix=, anchor=, showDetails=True, subTab=, questId=, challengeID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.utils.showModeSelectorWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (provider=, subSelectorCallback=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.showPersonalMissionCampaignSelectorWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.hangar.presenters.utils.showServiceRecordWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.utils.showStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defaultSection=for_sell, tabId=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.showTechTree

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.showTournaments

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.showViewByAlias

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.utils.take3DStyles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customizationSerivce)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MenuItemEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.utils.MenuItemEntry - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MenuItemEntry._make (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MenuItemEntry - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MenuItemEntry._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MenuItemEntry - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.utils.MenuItemEntry.handler (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.utils.MenuItemEntry - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MenuItemEntry._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MenuItemEntry - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.utils.MenuItemEntry.enabledCondition (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.utils.MenuItemEntry - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.utils.MenuItemEntry.showCondition (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.utils.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.utils - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.utils - **EXPOSES_RUNTIME_INSTANCE** -> BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.utils.GUINode - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.utils.GUINode - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.GUINode._make (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.GUINode - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.utils.GUINode.id (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.utils.GUINode - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.GUINode._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.GUINode - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.utils.GUINode.state (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.utils.GUINode - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.GUINode._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.GUINode - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.utils.GUINode.unlockProps (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.utils - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MainMenuModel.setClanEmblem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MainMenuModel.setHasTechTreeEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MainMenuModel.getClanEmblem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MainMenuModel.getModeName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MainMenuModel.getMenuItemsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MainMenuModel.setModeName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MainMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MainMenuModel.getMenuItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MainMenuModel.setMenuItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MainMenuModel.getHasTechTreeEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MainMenuModel.setModeId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MainMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MainMenuModel.getModeId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.utils.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.utils.MenuItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.utils.MenuItemModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MenuItemModel.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MenuItemModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MenuItemModel.setName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MenuItemModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.utils.MenuItemModel.notification (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.utils.MenuItemModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MenuItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MenuItemModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MenuItemModel.getNotificationType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MenuItemModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MenuItemModel.getName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils.MenuItemModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.utils.MenuItemModel.setState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.utils - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.utils - **EXPOSES_RUNTIME_INSTANCE** -> BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)