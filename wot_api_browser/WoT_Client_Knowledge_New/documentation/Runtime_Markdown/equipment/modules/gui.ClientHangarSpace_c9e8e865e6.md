# gui.ClientHangarSpace

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.ClientHangarSpace
- **Objects:** 246
- **Updated:** 2026-12-02 11:00:39

## Objects

### gui.ClientHangarSpace

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/ClientHangarSpace.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "CallableProviderType", 
    "ClientHangarSpace", 
    "FULL_VISIBILITY_TAG_IDS", 
    "HANGAR_VISIBILITY_TAGS", 
    "HangarConfig", 
    "IEpicBattleMetaGameController", 
    "IGuiItemsFactory", 
    "IHangarSpace", 
    "IIGRController", 
    "IMapActivities", 
    "ISettingsCore", 
    "ITurretAndGunAngles", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "Math", 
    "MusicControllerWWISE", 
    "ResMgr", 
    "SERVER_CMD_CHANGE_HANGAR", 
    "SERVER_CMD_CHANGE_HANGAR_ALT", 
    "SERVER_CMD_CHANGE_HANGAR_PREM", 
    "SpaceVisibilityFlagsFactory", 
    "VisualScriptTag", 
    "_CFG", 
    "_CUSTOMIZATION_HANGAR_SETTINGS_SEC", 
    "_ClientHangarSpacePathOverride", 
    "_DEFAULT_SPACES_PATH", 
    "_EVENT_HANGAR_PATHS", 
    "_HANGAR_CFGS", 
    "_IGR_HANGAR_PATH_KEY", 
    "_LOGIN_BLACK_BG_IMG", 
    "_SECONDARY_HANGAR_SETTINGS_SEC", 
    "_createMatrix", 
    "_getHangarKey", 
    "_getHangarPath", 
    "_getHangarType", 
    "_getHangarVisibilityMask", 
    "_getSpaceNameFromPath", 
    "_loadVisualScript", 
    "_logger", 
    "_readHangarSettings", 
    "absolute_import", 
    "constants", 
    "copy", 
    "customizationHangarCFG", 
    "dependency", 
    "g_clientHangarSpaceOverride", 
    "g_playerEvents", 
    "getDefaultHangarPath", 
    "getHangarFullVisibilityMask", 
    "getLogger", 
    "hangarCFG", 
    "itertools", 
    "makeMultiPlanProvider", 
    "readVisualScriptPlans", 
    "secondaryHangarCFG", 
    "viewkeys"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.CallableProviderType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ARENA", 
    "DEATH_ZONES", 
    "ENTITY", 
    "HANGAR", 
    "LOOT"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Python API and Object Model

### gui.ClientHangarSpace.ClientHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_ClientHangarSpace__closeOptimizedRegion", 
    "_ClientHangarSpace__destroy", 
    "_ClientHangarSpace__waitLoadingSpace", 
    "create", 
    "destroy", 
    "epicController", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getSpace", 
    "getSpaceID", 
    "getVehicleEntity", 
    "igrCtrl", 
    "itemsFactory", 
    "mapActivities", 
    "moveVehicleTo", 
    "recreateVehicle", 
    "removeVehicle", 
    "setVehicleSelectable", 
    "settingsCore", 
    "spaceLoaded", 
    "spaceLoading", 
    "spacePath", 
    "turretAndGunAngles", 
    "updateAnchorsParams", 
    "updateVehicleCustomization", 
    "updateVehicleDescriptor", 
    "vehicleEntityId", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace._ClientHangarSpace__closeOptimizedRegion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace._ClientHangarSpace__destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace._ClientHangarSpace__waitLoadingSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace.getSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Client-Server Communication, User Interface

### gui.ClientHangarSpace.ClientHangarSpace.moveVehicleTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.ClientHangarSpace.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.ClientHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.ClientHangarSpace.setVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.ClientHangarSpace.spaceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace.updateVehicleCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Hangar and Garage, Client-Server Communication, Vehicle Customization, User Interface

### gui.ClientHangarSpace.ClientHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Vehicles, Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ClientHangarSpace.vehicleEntityId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Client-Server Communication, User Interface

### gui.ClientHangarSpace.ClientHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, User Interface, Hangar and Garage

### gui.ClientHangarSpace.HANGAR_VISIBILITY_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL_BITS_DEFAULT", 
    "FIRST_BIT_RANKED", 
    "FIRST_BIT_REGIONS", 
    "IDS", 
    "LAYERS", 
    "NAMES", 
    "RANKED_TAGS", 
    "REGIONS"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, User Interface, Hangar and Garage

### gui.ClientHangarSpace.HangarConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "camCapsuleGunScale", 
    "camCapsuleScale", 
    "camMinDistVehicleHullLengthK", 
    "cameraName", 
    "cfg", 
    "emblemsAlphaDamaged", 
    "emblemsAlphaUndamaged", 
    "get", 
    "loadConfig", 
    "loadConfigValue", 
    "loadCustomizationConfig", 
    "loadDefaultHangarConfig", 
    "loadSecondaryConfig", 
    "pivotTransform", 
    "shadowDefaultTextureName", 
    "shadowDeferredYOffset", 
    "shadowEmptyTextureName", 
    "shadowForwardYOffset", 
    "shadowLightDir", 
    "shadowModelName", 
    "translation", 
    "vStartAngles", 
    "vStartPos", 
    "vehicleGunPitch", 
    "vehicleTurretYaw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.HangarConfig.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.HangarConfig"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.HangarConfig.loadConfig

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.HangarConfig"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.HangarConfig.loadConfigValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.HangarConfig"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.HangarConfig.loadCustomizationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.HangarConfig"
}

**Additional Topics:** Hangar and Garage, Client-Server Communication, Vehicle Customization, User Interface

### gui.ClientHangarSpace.HangarConfig.loadDefaultHangarConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xml, hangarPathKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.HangarConfig"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.HangarConfig.loadSecondaryConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.HangarConfig"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.IEpicBattleMetaGameController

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

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Client-Server Communication, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.ClientHangarSpace.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IGuiItemsFactory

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

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Hangar and Garage, Client-Server Communication, Vehicle Customization, User Interface

### gui.ClientHangarSpace.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

### gui.ClientHangarSpace.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Progression and Economy

### gui.ClientHangarSpace.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Turrets and Guns

### gui.ClientHangarSpace.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Client-Server Communication, User Interface

### gui.ClientHangarSpace.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Client-Server Communication, Vehicle Customization

### gui.ClientHangarSpace.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Store and Purchases

### gui.ClientHangarSpace.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Store and Purchases

### gui.ClientHangarSpace.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Client-Server Communication, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Vehicles, Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.ClientHangarSpace.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, User Interface

### gui.ClientHangarSpace.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IIGRController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IIGRController.getRoomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IIGRController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IIGRController.getXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IIGRController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IMapActivities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "generateOfflineActivities", 
    "setPauseVisuals", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IMapActivities.generateOfflineActivities

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IMapActivities"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IMapActivities.setPauseVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IMapActivities"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IMapActivities.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, targetTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IMapActivities"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.IMapActivities.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.IMapActivities"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ISettingsCore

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

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** User Interface, Client-Server Communication, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.ITurretAndGunAngles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "destroy", 
    "getGunPitch", 
    "getTurretYaw", 
    "init", 
    "reset", 
    "set"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Turrets and Guns

### gui.ClientHangarSpace.ITurretAndGunAngles.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ITurretAndGunAngles"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, User Interface, Hangar and Garage

### gui.ClientHangarSpace.ITurretAndGunAngles.getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ITurretAndGunAngles"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Turrets and Guns

### gui.ClientHangarSpace.ITurretAndGunAngles.getTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ITurretAndGunAngles"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Turrets and Guns

### gui.ClientHangarSpace.ITurretAndGunAngles.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ITurretAndGunAngles"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Turrets and Guns

### gui.ClientHangarSpace.ITurretAndGunAngles.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ITurretAndGunAngles"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Turrets and Guns

### gui.ClientHangarSpace.ITurretAndGunAngles.set

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.ITurretAndGunAngles"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Turrets and Guns

### gui.ClientHangarSpace.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.ClientHangarSpace.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.ClientHangarSpace.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.SERVER_CMD_CHANGE_HANGAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cmd_change_hangar

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.SERVER_CMD_CHANGE_HANGAR_ALT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cmd_change_hangar_alt

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.SERVER_CMD_CHANGE_HANGAR_PREM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cmd_change_hangar_prem

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.SpaceVisibilityFlagsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_g_cache", 
    "create"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, User Interface, Hangar and Garage

### gui.ClientHangarSpace.SpaceVisibilityFlagsFactory.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace.SpaceVisibilityFlagsFactory"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, User Interface, Hangar and Garage

### gui.ClientHangarSpace.VisualScriptTag

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

visualScript

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace._CUSTOMIZATION_HANGAR_SETTINGS_SEC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customizationHangarSettings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Hangar and Garage, Client-Server Communication, Vehicle Customization, User Interface

### gui.ClientHangarSpace._ClientHangarSpacePathOverride

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ClientHangarSpacePathOverride__onDisconnected", 
    "destroy", 
    "hangarSpace", 
    "setPath", 
    "setPremium"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Hangar and Garage

### gui.ClientHangarSpace._ClientHangarSpacePathOverride._ClientHangarSpacePathOverride__onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace._ClientHangarSpacePathOverride"
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Hangar and Garage

### gui.ClientHangarSpace._ClientHangarSpacePathOverride.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace._ClientHangarSpacePathOverride"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, File System and Packages, User Interface

### gui.ClientHangarSpace._ClientHangarSpacePathOverride.setPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace._ClientHangarSpacePathOverride"
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Hangar and Garage

### gui.ClientHangarSpace._ClientHangarSpacePathOverride.setPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ClientHangarSpace._ClientHangarSpacePathOverride"
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Hangar and Garage

### gui.ClientHangarSpace._DEFAULT_SPACES_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

spaces

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Hangar and Garage

### gui.ClientHangarSpace._IGR_HANGAR_PATH_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

igrPremHangarPath

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Hangar and Garage

### gui.ClientHangarSpace._LOGIN_BLACK_BG_IMG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/maps/login/blackBg.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace._SECONDARY_HANGAR_SETTINGS_SEC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

secondaryHangarSettings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace._createMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scale, angles, pos)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace._getHangarKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace._getHangarPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isPremium, isPremIGR)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Hangar and Garage

### gui.ClientHangarSpace._getHangarType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isPremium)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace._getHangarVisibilityMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isPremium, spacePath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, User Interface, Hangar and Garage

### gui.ClientHangarSpace._getSpaceNameFromPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Hangar and Garage

### gui.ClientHangarSpace._loadVisualScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cfg, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace._logger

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

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.ClientHangarSpace._readHangarSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.ClientHangarSpace.customizationHangarCFG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage, Client-Server Communication, Vehicle Customization, User Interface

### gui.ClientHangarSpace.g_clientHangarSpaceOverride

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.ClientHangarSpace._ClientHangarSpacePathOverride"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.ClientHangarSpace.getDefaultHangarPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isPremium)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Hangar and Garage

### gui.ClientHangarSpace.getHangarFullVisibilityMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spacePath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, User Interface, Hangar and Garage

### gui.ClientHangarSpace.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.ClientHangarSpace.hangarCFG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.makeMultiPlanProvider

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.readVisualScriptPlans

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.secondaryHangarCFG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.ClientHangarSpace.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Hangar and Garage

## Relationships

- gui.ClientHangarSpace.ClientHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.recreateVehicle (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.spaceLoaded (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.setVehicleSelectable (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.removeVehicle (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.ClientHangarSpace.spacePath (Runtime property descriptor)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.ClientHangarSpace.visibilityMask (Runtime property descriptor)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.updateVehicleCustomization (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.create (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.ClientHangarSpace.vehicleEntityId (Runtime property descriptor)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.getSpaceID (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.spaceLoading (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace._ClientHangarSpace__waitLoadingSpace (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.getSpace (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.destroy (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace._ClientHangarSpace__closeOptimizedRegion (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.moveVehicleTo (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace._ClientHangarSpace__destroy (Runtime class dictionary)
- gui.ClientHangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.ClientHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.ClientHangarSpace.SpaceVisibilityFlagsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ClientHangarSpace.SpaceVisibilityFlagsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.SpaceVisibilityFlagsFactory.create (Runtime class dictionary)
- gui.ClientHangarSpace - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.ClientHangarSpace.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ClientHangarSpace - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientHangarSpace._ClientHangarSpacePathOverride (Instance found in module global namespace)
- gui.ClientHangarSpace - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.ClientHangarSpace.IIGRController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.ClientHangarSpace.IIGRController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IIGRController.getXPFactor (Runtime class dictionary)
- gui.ClientHangarSpace.IIGRController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IIGRController.getRoomType (Runtime class dictionary)
- gui.ClientHangarSpace - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.ClientHangarSpace - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.ClientHangarSpace.IMapActivities - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ClientHangarSpace.IMapActivities - **DECLARES_METHOD** -> gui.ClientHangarSpace.IMapActivities.start (Runtime class dictionary)
- gui.ClientHangarSpace.IMapActivities - **DECLARES_METHOD** -> gui.ClientHangarSpace.IMapActivities.setPauseVisuals (Runtime class dictionary)
- gui.ClientHangarSpace.IMapActivities - **DECLARES_METHOD** -> gui.ClientHangarSpace.IMapActivities.generateOfflineActivities (Runtime class dictionary)
- gui.ClientHangarSpace.IMapActivities - **DECLARES_METHOD** -> gui.ClientHangarSpace.IMapActivities.stop (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.ISettingsCore.isReady (Runtime property descriptor)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.applySetting (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.fini (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.packSettings (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.clear (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.init (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.getSetting (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.ISettingsCore.storages (Runtime property descriptor)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.ISettingsCore.options (Runtime property descriptor)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.applySettings (Runtime class dictionary)
- gui.ClientHangarSpace.ISettingsCore - **DECLARES_METHOD** -> gui.ClientHangarSpace.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.IHangarSpace.space (Runtime property descriptor)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.init (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.destroy (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.IHangarSpace.isPremium (Runtime property descriptor)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.IHangarSpace.spaceID (Runtime property descriptor)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.IHangarSpace.spacePath (Runtime property descriptor)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.IHangarSpace.inited (Runtime property descriptor)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.ClientHangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.ClientHangarSpace.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.ClientHangarSpace.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.ClientHangarSpace.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.ClientHangarSpace - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.ClientHangarSpace.ITurretAndGunAngles - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ClientHangarSpace.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.ClientHangarSpace.ITurretAndGunAngles.reset (Runtime class dictionary)
- gui.ClientHangarSpace.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.ClientHangarSpace.ITurretAndGunAngles.init (Runtime class dictionary)
- gui.ClientHangarSpace.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.ClientHangarSpace.ITurretAndGunAngles.set (Runtime class dictionary)
- gui.ClientHangarSpace.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.ClientHangarSpace.ITurretAndGunAngles.getGunPitch (Runtime class dictionary)
- gui.ClientHangarSpace.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.ClientHangarSpace.ITurretAndGunAngles.destroy (Runtime class dictionary)
- gui.ClientHangarSpace.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.ClientHangarSpace.ITurretAndGunAngles.getTurretYaw (Runtime class dictionary)
- gui.ClientHangarSpace - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.ClientHangarSpace - **IMPORTS** -> MusicControllerWWISE (Runtime module namespace reference)
- gui.ClientHangarSpace.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.ClientHangarSpace.IGuiItemsFactory - **DECLARES_METHOD** -> gui.ClientHangarSpace.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.ClientHangarSpace - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.ClientHangarSpace - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.ClientHangarSpace - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.ClientHangarSpace._ClientHangarSpacePathOverride - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ClientHangarSpace._ClientHangarSpacePathOverride - **DECLARES_METHOD** -> gui.ClientHangarSpace._ClientHangarSpacePathOverride.destroy (Runtime class dictionary)
- gui.ClientHangarSpace._ClientHangarSpacePathOverride - **DECLARES_METHOD** -> gui.ClientHangarSpace._ClientHangarSpacePathOverride._ClientHangarSpacePathOverride__onDisconnected (Runtime class dictionary)
- gui.ClientHangarSpace._ClientHangarSpacePathOverride - **DECLARES_METHOD** -> gui.ClientHangarSpace._ClientHangarSpacePathOverride.setPremium (Runtime class dictionary)
- gui.ClientHangarSpace._ClientHangarSpacePathOverride - **DECLARES_METHOD** -> gui.ClientHangarSpace._ClientHangarSpacePathOverride.setPath (Runtime class dictionary)
- gui.ClientHangarSpace.HangarConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ClientHangarSpace.HangarConfig - **DECLARES_METHOD** -> gui.ClientHangarSpace.HangarConfig.loadSecondaryConfig (Runtime class dictionary)
- gui.ClientHangarSpace.HangarConfig - **DECLARES_METHOD** -> gui.ClientHangarSpace.HangarConfig.get (Runtime class dictionary)
- gui.ClientHangarSpace.HangarConfig - **DECLARES_METHOD** -> gui.ClientHangarSpace.HangarConfig.loadConfigValue (Runtime class dictionary)
- gui.ClientHangarSpace.HangarConfig - **DECLARES_METHOD** -> gui.ClientHangarSpace.HangarConfig.loadDefaultHangarConfig (Runtime class dictionary)
- gui.ClientHangarSpace.HangarConfig - **DECLARES_METHOD** -> gui.ClientHangarSpace.HangarConfig.loadCustomizationConfig (Runtime class dictionary)
- gui.ClientHangarSpace.HangarConfig - **DECLARES_METHOD** -> gui.ClientHangarSpace.HangarConfig.loadConfig (Runtime class dictionary)