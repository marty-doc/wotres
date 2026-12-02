# comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers
- **Objects:** 296
- **Updated:** 2026-12-02 10:58:16

## Objects

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_c11n_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "CustomizationTabs", 
    "CustomizationType", 
    "EditableStyleMode", 
    "GUI_ITEM_TYPE", 
    "IComp7Controller", 
    "ICustomizationService", 
    "IEventsCache", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "REQ_CRITERIA", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_currentVehicle", 
    "getComp7Criteria", 
    "getComp7DossierStats", 
    "getComp7ProgressionStyle", 
    "getComp7ProgressionStyleCamouflage", 
    "getMaxLevelAndBattlesVehicleSortKey", 
    "getPreviewOutfit", 
    "getStylePreviewVehicle", 
    "getVehicleForStyle", 
    "hasVehicleForCustomization", 
    "isC11nItemTokenAttainable", 
    "logging", 
    "qualificationQuestIDBySeasonNumber", 
    "selectStyleAndDecalInC11nHangar", 
    "serializeToken", 
    "shuffle", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.CustomizationTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ALL", 
    "ALWAYS_ENABLED", 
    "ATTACHMENTS", 
    "CAMOUFLAGES", 
    "DEFAULT", 
    "EMBLEMS", 
    "INSCRIPTIONS", 
    "ITEM_TYPES", 
    "MODES", 
    "MODIFICATIONS", 
    "PAINTS", 
    "PROJECTION_DECALS", 
    "REGIONS", 
    "SLOT_TYPES", 
    "STAT_TRACKERS", 
    "STYLES", 
    "STYLES_2D", 
    "STYLES_3D", 
    "TABS_WITH_RARITY", 
    "TAB_NAMES", 
    "TAB_TO_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.CustomizationType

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

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_EditableStyleMode__getSuitableIntCD", 
    "_EditableStyleMode__installItemToAllAreas", 
    "_EditableStyleMode__processDependentTypes", 
    "_EditableStyleMode__saveDiffs", 
    "_applyItems", 
    "_cancelChanges", 
    "_fillOutfits", 
    "_getAnchorVOs", 
    "_installItem", 
    "_iterOutfitsWithoutItem", 
    "_onStart", 
    "_onStop", 
    "_onVehicleChangeStarted", 
    "_removeItem", 
    "_selectItem", 
    "_selectSlot", 
    "_sellItem", 
    "_settingsCore", 
    "_validateItem", 
    "baseOutfits", 
    "changeCamouflageColor", 
    "changeCamouflageScale", 
    "clearStyle", 
    "getAnchorParams", 
    "getComponentFromSlot", 
    "getDependenciesData", 
    "getItemFromSlot", 
    "getItemInventoryCount", 
    "getPurchaseItems", 
    "getSlotDataFromBaseOutfit", 
    "getSlotDataFromSlot", 
    "getStyleProgressionLevel", 
    "installItemToAllSeasons", 
    "isBaseItem", 
    "isPossibleToInstallItemForAllSeasons", 
    "style"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__getSuitableIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unsuitableItem, dependentByType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__installItemToAllAreas

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__processDependentTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selItemTypeID, selItemID, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Platform and System Integration

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__saveDiffs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._fillOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._getAnchorVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._iterOutfitsWithoutItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._onStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._onStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._validateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Security and Validation

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.baseOutfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.changeCamouflageColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, paletteIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.changeCamouflageScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.clearStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getComponentFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getDependenciesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getItemFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getItemInventoryCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getPurchaseItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getSlotDataFromBaseOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getSlotDataFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getStyleProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.installItemToAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, slotData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.isBaseItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.isPossibleToInstallItemForAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.style

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService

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

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory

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

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache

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

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getComp7Criteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getComp7DossierStats

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getComp7ProgressionStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getComp7ProgressionStyleCamouflage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getMaxLevelAndBattlesVehicleSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getPreviewOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getStylePreviewVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getVehicleForStyle

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.hasVehicleForCustomization

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.isC11nItemTokenAttainable

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.qualificationQuestIDBySeasonNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.selectStyleAndDecalInC11nHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (c11n, items, styleCD, decalCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.serializeToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (styleId, group)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.shuffle

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createTankman (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createBadge (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createShell (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getGroups (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.isStarted (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.start (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getActions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getDependenciesData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getSlotDataFromSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._onStart (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getStyleProgressionLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._onStop (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._onVehicleChangeStarted (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__saveDiffs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._selectSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.style (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getComponentFromSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.changeCamouflageScale (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.clearStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._validateItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._removeItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.changeCamouflageColor (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getItemInventoryCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._fillOutfits (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.installItemToAllSeasons (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__installItemToAllAreas (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._selectItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.isBaseItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getPurchaseItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._cancelChanges (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._applyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._installItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._getAnchorVOs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__processDependentTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.isPossibleToInstallItemForAllSeasons (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.baseOutfits (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__getSuitableIntCD (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getSlotDataFromBaseOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._iterOutfitsWithoutItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getItemFromSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.NONE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.SHELL (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.SECRET (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.BADGE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.ALL (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.CustomizationTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)