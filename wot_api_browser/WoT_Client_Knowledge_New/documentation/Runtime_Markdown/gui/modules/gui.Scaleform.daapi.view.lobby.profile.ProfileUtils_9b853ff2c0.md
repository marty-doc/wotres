# gui.Scaleform.daapi.view.lobby.profile.ProfileUtils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.profile.ProfileUtils
- **Objects:** 188
- **Updated:** 2026-12-02 11:01:45

## Objects

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "AVERAGE_SECTION_FALLOUT_FIELDS", 
    "AVERAGE_SECTION_FIELDS", 
    "BATTLE_ROYALE_SECTION_FIELDS", 
    "BATTLE_ROYALE_STATISTICS_LAYOUT", 
    "BATTLE_ROYALE_VEHICLE_STATISTICS_LAYOUT", 
    "BR_AVERAGE_SECTION_FIELDS", 
    "BR_RECORD_SECTION_FIELDS", 
    "BR_VEHICLE_RECORD_SECTION_FIELDS", 
    "COMMON_SECTION_FALLOUT_FIELDS", 
    "COMMON_SECTION_FIELDS", 
    "DetailedStatisticsUtils", 
    "FALLOUT_STATISTICS_LAYOUT", 
    "HeaderItemsTypes", 
    "IItemsCache", 
    "ILobbyContext", 
    "LOG_ERROR", 
    "PROFILE", 
    "ProfileUtils", 
    "RECORD_SECTION_FALLOUT_FIELDS", 
    "RECORD_SECTION_FIELDS", 
    "STATISTICS_LAYOUT", 
    "_AbstractField", 
    "_ArmorusingField", 
    "_AssistedStunDmgField", 
    "_AveragePositionBR", 
    "_AverageVehicleLevelBR", 
    "_AvgAssistedStunDmgField", 
    "_AvgDestroyedField", 
    "_AvgDmgField", 
    "_AvgEnemiesSpottedField", 
    "_AvgHealthRepairField", 
    "_AvgReceivedDmgField", 
    "_AvgStunNumberField", 
    "_BattleRoyaleBattlesCountField", 
    "_BattleRoyaleWinsEfficiencyField", 
    "_BattlesCountField", 
    "_CapturePointsField", 
    "_DamageCoefficientField", 
    "_DestructionCoefficientField", 
    "_DroppedPointsField", 
    "_FalloutStatsBlock", 
    "_HitsField", 
    "_MaxBattleDamageBR", 
    "_MaxBattleDamageVehicleBR", 
    "_MaxBattleFragsBR", 
    "_MaxBattleFragsVehicleBR", 
    "_MaxBattleXPBR", 
    "_MaxBattleXPVehicleBR", 
    "_MaxDamageField", 
    "_MaxDestroyedField", 
    "_MaxVehicleStatsBlock", 
    "_MaxXPField", 
    "_OnlyAccountField", 
    "_OnlyTechniqueField", 
    "_StunFieldMixin", 
    "_StunNumberField", 
    "_SurvivalField", 
    "_TotalVehiclesField", 
    "_VehiclesStatsBlock", 
    "_WinsEfficiencyField", 
    "_WinsField", 
    "_avgAssignedDmgField", 
    "_avgDetectedField", 
    "_avgExpField", 
    "_emptyField", 
    "_flagsAbsorbedField", 
    "_flagsDeliveredField", 
    "_maxWinPointsField", 
    "_totalVehiclesField", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "getProfileCommonInfo", 
    "i18n", 
    "style", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDetailedDataObject", 
    "getStatistics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils.getDetailedDataObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils.getStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData, isCurrentUser, layout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.HeaderItemsTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COMMON", 
    "RATIO", 
    "VALUES", 
    "VALUE_PREFIX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 697, 
  "attribute_names": [
    "PROFILE_DROPDOWN_BATTLESTYPE", 
    "PROFILE_DROPDOWN_EXISTENCE", 
    "PROFILE_DROPDOWN_LABELS_ALL", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESOLO", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESQUAD", 
    "PROFILE_DROPDOWN_LABELS_CLAN", 
    "PROFILE_DROPDOWN_LABELS_COMP7", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_DRAGON", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_GRIFFIN", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_MANTICORE", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_PEGASUS", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_1", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_2", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_3", 
    "PROFILE_DROPDOWN_LABELS_ENUM", 
    "PROFILE_DROPDOWN_LABELS_EPICRANDOM", 
    "PROFILE_DROPDOWN_LABELS_FALLOUT", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_BATTLES", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_SORTIES", 
    "PROFILE_DROPDOWN_LABELS_HISTORICAL", 
    "PROFILE_DROPDOWN_LABELS_RANDOM", 
    "PROFILE_DROPDOWN_LABELS_RANKED", 
    "PROFILE_DROPDOWN_LABELS_RANKED_10X10", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM_SEASON", 
    "PROFILE_DROPDOWN_LABELS_TEAM", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_ARMORUSING", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_ARMORUSING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_ARMORUSING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGRECEIVEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGRECEIVEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGRECEIVEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_BATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_BATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_BATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_HITS", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_HITS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_HITS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_WINS", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_WINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_WINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DROPPEDCAPTUREPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_DROPPEDCAPTUREPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DROPPEDCAPTUREPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSABSORBED", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSABSORBED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSABSORBED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSDELIVERED", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSDELIVERED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSDELIVERED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLESWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLESWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_ATTACKS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_ATTACKS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_DEFENCES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_DEFENCES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_AVGRESOURCES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_AVGRESOURCES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_TOTALRESOURCES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_TOTALRESOURCES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIEWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIEWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLES", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLESWINSEFFICIENCY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLESWINSEFFICIENCY_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLESWINSEFFICIENCY_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_LOOTING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_LOOTING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_RESOURCE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_RESOURCE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIE", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIEWINSEFFICIENCY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIEWINSEFFICIENCY_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIEWINSEFFICIENCY_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_HITS", 
    "PROFILE_PARAMS_TOOLTIP_HITS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_HITS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_KDR", 
    "PROFILE_PARAMS_TOOLTIP_KDR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_KDR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERY", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERYDISABLED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERYDISABLED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERY_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERY_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXPDISABLED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXPDISABLED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXVICTORYPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_MAXVICTORYPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXVICTORYPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINSERIES", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINSERIES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINSERIES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_POICAPTURED", 
    "PROFILE_PARAMS_TOOLTIP_POICAPTURED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_POICAPTURED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGFRAGS", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGFRAGS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGFRAGS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGPOINTS_BODY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE.get_ranked_season_lbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE.profile_dropdown_labels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "PERCENT_SYMBOL", 
    "UNAVAILABLE_SYMBOL", 
    "UNAVAILABLE_VALUE", 
    "VIEW_TYPE_CHARTS", 
    "VIEW_TYPE_TABLE", 
    "VIEW_TYPE_TABLES", 
    "createToolTipData", 
    "formatEfficiency", 
    "formatFloatPercent", 
    "getAvailableValueStr", 
    "getAvgDamageBlockedValue", 
    "getEfficiencyPercent", 
    "getFormattedWinsEfficiency", 
    "getIconPath", 
    "getLabelDataObject", 
    "getLabelViewTypeDataObject", 
    "getRecordTooltipDataByVehicle", 
    "getTotalBattlesHeaderParam", 
    "getValueOrUnavailable", 
    "getVehicleRecordTooltipData", 
    "itemsCache", 
    "packLditItemData", 
    "packProfileCommonInfo", 
    "packProfileDossierInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.createToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bodyParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.formatEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (coeff2, valueReceiveFunction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.formatFloatPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getAvailableValueStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getAvgDamageBlockedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getEfficiencyPercent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getFormattedWinsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getLabelDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getLabelViewTypeDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, data, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getRecordTooltipDataByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getTotalBattlesHeaderParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData, description, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getValueOrUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getVehicleRecordTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, getValueMethod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.packLditItemData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.packProfileCommonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.packProfileDossierInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData", 
    "isVisible", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_buildData", 
    "_getOtherStrings", 
    "_getSelfStrings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin", 
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField._getOtherStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField._getSelfStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AveragePositionBR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AveragePositionBR._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AveragePositionBR"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AverageVehicleLevelBR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AverageVehicleLevelBR._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AverageVehicleLevelBR"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_buildData", 
    "_getOtherStrings", 
    "_getSelfStrings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin", 
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField._getOtherStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField._getSelfStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDestroyedField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDestroyedField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDestroyedField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDmgField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDmgField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDmgField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgEnemiesSpottedField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgEnemiesSpottedField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgEnemiesSpottedField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgHealthRepairField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgHealthRepairField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgHealthRepairField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgReceivedDmgField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgReceivedDmgField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgReceivedDmgField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin", 
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleBattlesCountField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleBattlesCountField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleBattlesCountField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleWinsEfficiencyField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleWinsEfficiencyField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleWinsEfficiencyField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._CapturePointsField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._CapturePointsField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._CapturePointsField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DroppedPointsField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DroppedPointsField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DroppedPointsField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getAvgVictoryPoints", 
    "getDeathsCount", 
    "getFlagsAbsorbed", 
    "getFlagsDelivered", 
    "getVictoryPoints"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getAvgVictoryPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getDeathsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getFlagsAbsorbed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getFlagsDelivered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getVictoryPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._HitsField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._HitsField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._HitsField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageVehicleBR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageVehicleBR._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageVehicleBR"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsVehicleBR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsVehicleBR._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsVehicleBR"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPVehicleBR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPVehicleBR._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPVehicleBR"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getMaxDamageVehicle", 
    "getMaxFragsVehicle", 
    "getMaxXpVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsMaxBlock"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock.getMaxDamageVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock.getMaxFragsVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock.getMaxXpVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField._buildTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isVisible", 
    "lobbyContext"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin", 
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._SurvivalField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._SurvivalField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._SurvivalField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._TotalVehiclesField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._TotalVehiclesField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._TotalVehiclesField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "VehiclesDossiersCut", 
    "_VehiclesDossiersCut", 
    "_getBattlesStats", 
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getBattlesStats", 
    "getMarkOfMasteryForVehicle", 
    "getMarksOfMastery", 
    "getVehicles"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlockAbstract"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.VehiclesDossiersCut

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._VehiclesDossiersCut

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

VehiclesDossiersCut(battlesCount, wins, xp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._getBattlesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, availableRange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._getVehDossiersCut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._packVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getBattlesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getMarkOfMasteryForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getMarksOfMastery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsEfficiencyField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsEfficiencyField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsEfficiencyField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsField._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsField"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._avgAssignedDmgField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._avgDetectedField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._avgExpField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._emptyField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._flagsAbsorbedField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._flagsDeliveredField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._maxWinPointsField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._totalVehiclesField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetData, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.getProfileCommonInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userName, dossier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleWinsEfficiencyField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleWinsEfficiencyField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleWinsEfficiencyField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._HitsField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._HitsField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._HitsField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.packProfileDossierInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getRecordTooltipDataByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.formatFloatPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.createToolTipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getTotalBattlesHeaderParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getLabelViewTypeDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.packLditItemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getVehicleRecordTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getEfficiencyPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getAvgDamageBlockedValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.packProfileCommonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getAvailableValueStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.formatEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getFormattedWinsEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getLabelDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getValueOrUnavailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsEfficiencyField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsEfficiencyField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsEfficiencyField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsMaxBlock (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock.getMaxFragsVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock.getMaxXpVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock.getMaxDamageVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.HeaderItemsTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils - **IMPORTS** -> gui.battle_results.components.style (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleBattlesCountField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleBattlesCountField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleBattlesCountField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageVehicleBR - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageVehicleBR - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageVehicleBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsVehicleBR - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsVehicleBR - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsVehicleBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField._getSelfStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField._getOtherStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getAvgVictoryPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getFlagsAbsorbed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getVictoryPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getDeathsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getFlagsDelivered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDmgField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDmgField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDmgField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgEnemiesSpottedField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgEnemiesSpottedField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgEnemiesSpottedField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AveragePositionBR - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AveragePositionBR - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AveragePositionBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AverageVehicleLevelBR - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AverageVehicleLevelBR - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AverageVehicleLevelBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgHealthRepairField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgHealthRepairField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgHealthRepairField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField._getSelfStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField._getOtherStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._SurvivalField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._SurvivalField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._SurvivalField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE.profile_dropdown_labels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE.get_ranked_season_lbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils.getStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils.getDetailedDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._TotalVehiclesField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._TotalVehiclesField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._TotalVehiclesField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._CapturePointsField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._CapturePointsField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._CapturePointsField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDestroyedField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDestroyedField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDestroyedField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgReceivedDmgField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgReceivedDmgField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgReceivedDmgField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock - **INHERITS** -> gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._packVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._VehiclesDossiersCut (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getBattlesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getMarkOfMasteryForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._getBattlesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.VehiclesDossiersCut (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DroppedPointsField - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DroppedPointsField - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DroppedPointsField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPVehicleBR - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPVehicleBR - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPVehicleBR._buildData (Runtime class dictionary)