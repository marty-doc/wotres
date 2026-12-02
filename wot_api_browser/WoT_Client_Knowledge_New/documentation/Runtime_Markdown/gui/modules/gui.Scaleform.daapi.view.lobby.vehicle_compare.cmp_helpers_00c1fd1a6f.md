# gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers
- **Objects:** 240
- **Updated:** 2026-12-02 11:02:26

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "BATTLE_BOOSTER_TYPE_NAME", 
    "BROTHERHOOD_SKILL_NAME", 
    "EQUIPMENT_TYPE_NAME", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IAppLoader", 
    "ICustomizationService", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "MODULES_INSTALLING_ORDER", 
    "NOT_AFFECTED_DEVICES", 
    "NOT_AFFECTED_EQUIPMENTS", 
    "NPS", 
    "OPTIONAL_DEVICE_TYPE_NAME", 
    "POP_UP_CRITERIA", 
    "ROLES_BY_SKILLS", 
    "SKILLS_BY_ROLES", 
    "SeasonType", 
    "Tankman", 
    "TopModulesChecker", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "absolute_import", 
    "applyCamouflage", 
    "createTankman", 
    "dependency", 
    "first", 
    "getCmpConfiguratorMainView", 
    "getSuitableCamouflage", 
    "getVehCrewInfo", 
    "getVehicleModules", 
    "getVehicleTopModules", 
    "isCamouflageSet", 
    "isEquipmentSame", 
    "isSkillMajor", 
    "itervalues", 
    "removeVehicleCamouflages", 
    "splitSkills", 
    "tankmen", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.BATTLE_BOOSTER_TYPE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleBooster

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.BROTHERHOOD_SKILL_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

brotherhood

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.EQUIPMENT_TYPE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

equipment

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.NPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BONUS_SKILL_ENABLING_FREQUENCY", 
    "MAX_BONUS_SKILLS_PER_ROLE", 
    "MAX_MAJOR_PERKS"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.OPTIONAL_DEVICE_TYPE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

optionalDevice

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 136, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.ROLES

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman._Tankman__packSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman._buildSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman._buildSkillsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman._equippedSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.availableSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bonusRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bonusSlotsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.brotherhoodIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.buildBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.canHaveBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.canLearnSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.canUseSkillsInCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.dismissedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.efficiencyRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.freeSkillsNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getExtensionLessIconWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getFullUserNameWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getNextLevelXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getNextSkillXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getPossibleSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getPossibleSkillsByRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.hasLowEfficiencyOnCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.hasSkillToLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isDismissed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isFemale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isInPremiumTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isInTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isMaxRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isMaxSkillEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isSearchableByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isUntrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.nativeTankRealRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.newSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.realRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.rebuildSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.rolesInNativeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.setBrotherhoodActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.setCombinedRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combinedRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillAlreadyLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillIsInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillsEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillsInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillsMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.updateBonusesFromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.vehicleBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.vehicleInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.vehicleNativeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.vehicleSlotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TopModulesChecker__check", 
    "_TopModulesChecker__vehicle", 
    "_comparators", 
    "_requestCriteria", 
    "clear", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker._TopModulesChecker__check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, functor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker.process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.applyCamouflage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.createTankman

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.getCmpConfiguratorMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.getSuitableCamouflage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.getVehCrewInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.getVehicleModules

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.getVehicleTopModules

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.isCamouflageSet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.isEquipmentSame

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipment1, equipment2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.isSkillMajor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, role)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.removeVehicleCamouflages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.splitSkills

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (selectedSkills)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker._TopModulesChecker__check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker.process (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.TopModulesChecker.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isRestorable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isInNativeTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.hasNewSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.combinedRoles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.vehicleDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.iconRank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.firstUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.loreDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isInSkin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.nationID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.itemTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skinID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.lastUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.freeSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isUntrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.roles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillRoles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillsInProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman._equippedSkinID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.roleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.itemTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isSearchableByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.ROLES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.availableSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.rankUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillsLevels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isInTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.dismissedAt (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.descriptor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.canLearnSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.newSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getKpi (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isDismissed (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman._buildSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bonusRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.vehicleInvID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.rebuildSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.realRoleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.roleUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bonusSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.skillsMap (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.isFemale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.fullUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.Tankman.earnedSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.changeSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.createBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.attachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.createLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.detachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.showLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.syncCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.getApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers.IAppLoader.destroyBattle (Runtime class dictionary)