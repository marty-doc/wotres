# gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders
- **Objects:** 158
- **Updated:** 2026-12-02 11:01:54

## Objects

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select/module_extenders.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AutoReloadParamsExtender", 
    "AutoShootParamsExtender", 
    "CONTINUOUS_SHOTS_PER_MINUTE", 
    "DualGunParamsExtender", 
    "GUI_ITEM_TYPE", 
    "ModuleParamsExtender", 
    "ROCKET_ACCELERATION_ENGINE_POWER", 
    "ReplaceModuleParamsExtender", 
    "RocketAccelerationParamsExtender", 
    "ServerSettingsManager", 
    "TURBOSHAFT_ENGINE_POWER", 
    "TurboshaftParamsExtender", 
    "UI_STORAGE_KEYS", 
    "VehicleEngine", 
    "VehicleGun", 
    "VehicleMechanicKeys", 
    "_ModuleParamExtendInfo", 
    "absolute_import", 
    "fittingSelectModuleExtenders", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "check", 
    "highlightCheck"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleModule, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender.highlightCheck

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "check", 
    "highlightCheck"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleModule, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender.highlightCheck

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.CONTINUOUS_SHOTS_PER_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

continuousShotsPerMinute

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "check", 
    "highlightCheck"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleModule, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender.highlightCheck

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ModuleParamsExtender__settingsKey", 
    "_ModuleParamsExtender__settingsUpdated", 
    "check", 
    "extendParamList", 
    "highlightCheck", 
    "updatedHighlightSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleModule, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.extendParamList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.highlightCheck

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.updatedHighlightSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ROCKET_ACCELERATION_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ReplaceModuleParamsExtender__replaceInfo", 
    "extendParamList"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender.extendParamList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "check", 
    "extendParamList", 
    "highlightCheck"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleModule, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender.extendParamList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender.highlightCheck

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 104, 
  "attribute_names": [
    "AIM_MAPPING", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_PASS", 
    "CONTACTS", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "GAME", 
    "GRAPHICS", 
    "Offset", 
    "QUESTS_PROGRESS", 
    "SCORE_PANEL", 
    "SECTIONS", 
    "SENIORITY_AWARDS", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "Section", 
    "_MAX_AUTO_RELOAD_HIGHLIGHTS_COUNT", 
    "_MAX_AUTO_SHOOT_HIGHLIGHTS_COUNT", 
    "_MAX_DUAL_ACCURACY_HIGHLIGHTS_COUNT", 
    "_MAX_DUAL_GUN_HIGHLIGHTS_COUNT", 
    "_MAX_ROCKET_ACCELERATION_HIGHLIGHTS_COUNT", 
    "_MAX_TURBOSHAFT_HIGHLIGHTS_COUNT", 
    "_MAX_TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "_ServerSettingsManager__checkUIHighlights", 
    "_buildAimSettings", 
    "_buildMarkersSettings", 
    "_buildSectionSettings", 
    "_extractValue", 
    "_hasKeyInSection", 
    "_mapValues", 
    "_setSettingsSections", 
    "_updateToVersion", 
    "applySettings", 
    "checkAutoReloadHighlights", 
    "checkAutoShootHighlights", 
    "checkDualAccuracyHighlights", 
    "checkDualGunHighlights", 
    "checkRocketAccelerationHighlights", 
    "checkTurboshaftHighlights", 
    "checkTwinGunHighlights", 
    "getAdvancedAchievementsEarningTimestamp", 
    "getAimSetting", 
    "getBPStorage", 
    "getBattleMattersQuestProgress", 
    "getBattleMattersQuestWasShowed", 
    "getDisableAnimTooltipFlag", 
    "getLastFullCompletedPM3OperationID", 
    "getLimitedUIProgress", 
    "getMarkersSetting", 
    "getNewYearStorage", 
    "getOnceOnlyHintsSetting", 
    "getOnceOnlyHintsSettings", 
    "getPM3InstalledVehDetails", 
    "getPM4InstalledVehDetails", 
    "getPersonalMission3Data", 
    "getPersonalMission4Data", 
    "getSection", 
    "getSectionSettings", 
    "getSections", 
    "getSessionStatsSettings", 
    "getSetting", 
    "getUIStorage", 
    "getUIStorage2", 
    "getVersion", 
    "getViewedReferralProgramSeason", 
    "isLimitedUICompleted", 
    "saveInBPStorage", 
    "saveInNewYearStorage", 
    "saveInUIStorage", 
    "saveInUIStorage2", 
    "setAdvancedAchievementsEarningTimestamp", 
    "setAimSettings", 
    "setBattleMattersQuestProgress", 
    "setBattleMattersQuestWasShowed", 
    "setDisableAnimTooltipFlag", 
    "setHintTutorialState", 
    "setLimitedUICompleted", 
    "setLimitedUIGroupProgress", 
    "setMarkersSettings", 
    "setOnceOnlyHintsSettings", 
    "setPM3VehDetailInstalled", 
    "setPM4OperationFirstEntrance", 
    "setPM4VehDetailInstalled", 
    "setPersonalMission3Data", 
    "setPersonalMission4Data", 
    "setQuestProgressSettings", 
    "setSectionSettings", 
    "setSections", 
    "setSessionStatsSettings", 
    "setSettings", 
    "setViewedReferralProgramSeason", 
    "settingsCache", 
    "updateBPStorageData", 
    "updateIsHintTutorial", 
    "updateUIStorageCounter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.BATTLE_BORDER_MAP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.BATTLE_COMM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.BATTLE_EVENTS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.BATTLE_PASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.CONTACTS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.CONTROLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.DAMAGE_INDICATOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.DAMAGE_LOG

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.GAME

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.GRAPHICS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.Offset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Offset(offset, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.QUESTS_PROGRESS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.SCORE_PANEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.SENIORITY_AWARDS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.SESSION_STATS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.SITUATIONAL_PERKS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.SOUND

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.Section

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Section(masks, offsets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._ServerSettingsManager__checkUIHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, maxVal, increase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._buildAimSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._buildMarkersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._buildSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._extractValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, storedValue, default, masks, offsets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._hasKeyInSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._mapValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, storingValue, masks, offsets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._setSettingsSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._updateToVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkAutoReloadHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkAutoShootHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkDualAccuracyHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkDualGunHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkRocketAccelerationHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkTurboshaftHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkTwinGunHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getAdvancedAchievementsEarningTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getAimSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getBPStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getBattleMattersQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getBattleMattersQuestWasShowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getDisableAnimTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getLastFullCompletedPM3OperationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getLimitedUIProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storageIdx, offset, ruleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getMarkersSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getNewYearStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getOnceOnlyHintsSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getOnceOnlyHintsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPM3InstalledVehDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPM4InstalledVehDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPersonalMission3Data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPersonalMission4Data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSessionStatsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getUIStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getUIStorage2

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getViewedReferralProgramSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.isLimitedUICompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInBPStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInNewYearStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInUIStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInUIStorage2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setAdvancedAchievementsEarningTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setAimSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setBattleMattersQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastSeenProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setBattleMattersQuestWasShowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setDisableAnimTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setHintTutorialState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint, hintSeen, tutorialSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setLimitedUICompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setLimitedUIGroupProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setMarkersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setOnceOnlyHintsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPM3VehDetailInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPM4OperationFirstEntrance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPM4VehDetailInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPersonalMission3Data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPersonalMission4Data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setQuestProgressSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sections, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSessionStatsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setViewedReferralProgramSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.updateBPStorageData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.updateIsHintTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.updateUIStorageCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TURBOSHAFT_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "check", 
    "extendParamList", 
    "highlightCheck"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleModule, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender.extendParamList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender.highlightCheck

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.UI_STORAGE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACHIEVEMENT_EDIT_VIEW_VISITED", 
    "AUTO_RELOAD_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOOT_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN", 
    "C11N_VEHICLE_LIST_HINT_ACTION_TAKEN", 
    "DISABLE_ANIMATED_TOOLTIP", 
    "DUAL_ACCURACY_HIGHLIGHTS_COUNTER", 
    "DUAL_GUN_HIGHLIGHTS_COUNTER", 
    "FIELD_POST_HINT_IS_SHOWN", 
    "IS_CONFIRM_EMAIL_OVERLAY_ALLOWED", 
    "LIMITED_UI_ALL_NOVICE_RULES_COMPLETED", 
    "MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN", 
    "NEW_C11N_SECTION_HINT_ACTION_TAKEN", 
    "ONE_TIME_GIFT_INTRO_SHOWN", 
    "OPTIONAL_DEVICE_SETUP_INTRO_SHOWN", 
    "POST_PROGRESSION_INTRO_SHOWN", 
    "REFERRAL_BUTTON_CIRCLES_SHOWN", 
    "ROCKET_ACCELERATION_HIGHLIGHTS_COUNTER", 
    "STEAM_ADD_EMAIL_OVERLAY_SHOWN", 
    "TURBOSHAFT_HIGHLIGHTS_COUNTER", 
    "TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "VEHICLE_C11N_FILTER_HINT_ACTION_TAKEN", 
    "VEH_PREVIEW_POST_PROGRESSION_BULLET_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "getConflictedEquipments", 
    "getInstalledVehicles", 
    "hasMechanic", 
    "iconName", 
    "isInstalled"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.getConflictedEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.hasMechanic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_defaultAmmo", 
    "_getDefaultAmmo", 
    "_getMaxAmmo", 
    "_getShortInfoKey", 
    "_maxAmmo", 
    "defaultAmmo", 
    "getDescriptor", 
    "getGUIEmblemID", 
    "getInstalledVehicles", 
    "getReloadingType", 
    "hasMechanic", 
    "iconName", 
    "isAutoReloadable", 
    "isAutoReloadableWithBoost", 
    "isAutoShoot", 
    "isClipGun", 
    "isDamageMutable", 
    "isDualGun", 
    "isInstalled", 
    "isLowChargeShotGun", 
    "isNonPiercingDamage", 
    "isTwinGun", 
    "maxAmmo", 
    "mayInstall", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun._getDefaultAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun._getMaxAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.defaultAmmo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getReloadingType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.hasMechanic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isAutoReloadable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isAutoReloadableWithBoost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isAutoShoot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isClipGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isDamageMutable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isDualGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isLowChargeShotGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isNonPiercingDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isTwinGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.maxAmmo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ModuleParamsExtenderData(param, replaceParam)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "param", 
    "replaceParam"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ModuleParamsExtenderData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ModuleParamsExtenderData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo.param

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo.replaceParam

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.fittingSelectModuleExtenders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo.param (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo.replaceParam (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.UI_STORAGE_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender.highlightCheck (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isDamageMutable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isTwinGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun._getMaxAmmo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isAutoShoot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.defaultAmmo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isAutoReloadable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getInstalledVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.userType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isNonPiercingDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun._getShortInfoKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.mayInstall (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.hasMechanic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.maxAmmo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isClipGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.iconName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun._getDefaultAmmo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getReloadingType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isLowChargeShotGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isDualGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isAutoReloadableWithBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender.highlightCheck (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkTurboshaftHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.BATTLE_EVENTS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.DAMAGE_INDICATOR (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSessionStatsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.GRAPHICS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.BATTLE_PASS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkDualGunHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.GAME (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getUIStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setOnceOnlyHintsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.updateBPStorageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getNewYearStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._buildAimSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getBattleMattersQuestProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPM4VehDetailInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._extractValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPersonalMission4Data (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPM3InstalledVehDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInNewYearStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.isLimitedUICompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkRocketAccelerationHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkDualAccuracyHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.Offset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._setSettingsSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPersonalMission3Data (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getDisableAnimTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.SITUATIONAL_PERKS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getVersion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getLastFullCompletedPM3OperationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPersonalMission4Data (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setMarkersSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setBattleMattersQuestWasShowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getAimSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getBPStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setQuestProgressSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.DAMAGE_LOG (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._mapValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSectionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.SESSION_STATS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getAdvancedAchievementsEarningTimestamp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.SENIORITY_AWARDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.SOUND (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInUIStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSessionStatsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._ServerSettingsManager__checkUIHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.Section (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getOnceOnlyHintsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInBPStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInUIStorage2 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getViewedReferralProgramSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._buildMarkersSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getLimitedUIProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkAutoReloadHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setLimitedUIGroupProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPM4InstalledVehDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSectionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkAutoShootHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._buildSectionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setLimitedUICompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setDisableAnimTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.SCORE_PANEL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setBattleMattersQuestProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getMarkersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setViewedReferralProgramSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setAimSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setHintTutorialState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setAdvancedAchievementsEarningTimestamp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.updateUIStorageCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getOnceOnlyHintsSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.BATTLE_COMM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPM4OperationFirstEntrance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.CONTACTS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPM3VehDetailInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getUIStorage2 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkTwinGunHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.CONTROLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPersonalMission3Data (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.BATTLE_BORDER_MAP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.QUESTS_PROGRESS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._hasKeyInSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._updateToVersion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.updateIsHintTutorial (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getBattleMattersQuestWasShowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.extendParamList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.highlightCheck (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.updatedHighlightSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender.extendParamList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender.extendParamList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender.highlightCheck (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender.extendParamList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender.highlightCheck (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender.highlightCheck (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.iconName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.getInstalledVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.hasMechanic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.isInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.getConflictedEquipments (Runtime class dictionary)