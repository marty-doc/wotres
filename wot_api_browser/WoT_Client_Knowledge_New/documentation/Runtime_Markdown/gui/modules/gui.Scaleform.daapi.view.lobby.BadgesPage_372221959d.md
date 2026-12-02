# gui.Scaleform.daapi.view.lobby.BadgesPage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.BadgesPage
- **Objects:** 223
- **Updated:** 2026-12-02 11:01:00

## Objects

### gui.Scaleform.daapi.view.lobby.BadgesPage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/BadgesPage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AccountSettings", 
    "BADGE", 
    "BadgesCollector", 
    "BadgesPage", 
    "BadgesPageMeta", 
    "BigWorld", 
    "GLOBAL_FLAG", 
    "IBadgesController", 
    "ICONS_SIZES", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "LAST_BADGES_VISIT", 
    "LAST_SELECTED_SUFFIX_BADGE_ID", 
    "R", 
    "TOOLTIPS", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getServerUTCTime", 
    "getTutorialGlobalStorage", 
    "makeBadgeVO", 
    "makeSuffixBadgeVO", 
    "makeTooltip", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 555, 
  "attribute_names": [
    "ACCOUNTPOPOVER_BADGE_TOOLTIP_BODY", 
    "ACCOUNTPOPOVER_BADGE_TOOLTIP_HEADER", 
    "BADGESPAGE_ACCOUNTCOMPLETION_BUTTON_CONFIRMEMAIL", 
    "BADGESPAGE_ACCOUNTCOMPLETION_BUTTON_PROVIDEEMAIL", 
    "BADGESPAGE_ACCOUNTCOMPLETION_BUTTON_SERVICEUNAVAILABLE", 
    "BADGESPAGE_ACCOUNTCOMPLETION_BUTTON_STATUSUPDATE", 
    "BADGESPAGE_BODY_UNCOLLECTED_TITLE", 
    "BADGESPAGE_DUMMY_BUTTON_LABEL", 
    "BADGESPAGE_DUMMY_DESCR", 
    "BADGESPAGE_DUMMY_TITLE", 
    "BADGESPAGE_HEADER_BACKBTN_DESCRLABEL", 
    "BADGESPAGE_HEADER_BACKBTN_LABEL", 
    "BADGESPAGE_HEADER_DESCR", 
    "BADGESPAGE_HEADER_SUFFIXSETTING_LABEL", 
    "BADGE_0", 
    "BADGE_0_DESCR", 
    "BADGE_1", 
    "BADGE_10", 
    "BADGE_100", 
    "BADGE_100_DESCR", 
    "BADGE_101", 
    "BADGE_101_DESCR", 
    "BADGE_102", 
    "BADGE_102_DESCR", 
    "BADGE_102_DESCR_LONG", 
    "BADGE_103", 
    "BADGE_103_DESCR", 
    "BADGE_104", 
    "BADGE_104_DESCR", 
    "BADGE_105", 
    "BADGE_105_DESCR", 
    "BADGE_106", 
    "BADGE_106_DESCR", 
    "BADGE_107", 
    "BADGE_107_DESCR", 
    "BADGE_108", 
    "BADGE_108_DESCR", 
    "BADGE_109", 
    "BADGE_109_DESCR", 
    "BADGE_10_DESCR", 
    "BADGE_10_SHORT", 
    "BADGE_11", 
    "BADGE_110", 
    "BADGE_110_DESCR", 
    "BADGE_111", 
    "BADGE_111_DESCR", 
    "BADGE_112", 
    "BADGE_112_DESCR", 
    "BADGE_113", 
    "BADGE_113_DESCR", 
    "BADGE_114", 
    "BADGE_114_DESCR", 
    "BADGE_115", 
    "BADGE_115_DESCR", 
    "BADGE_116", 
    "BADGE_116_DESCR", 
    "BADGE_117", 
    "BADGE_117_DESCR", 
    "BADGE_118", 
    "BADGE_118_DESCR", 
    "BADGE_119", 
    "BADGE_119_DESCR", 
    "BADGE_11_DESCR", 
    "BADGE_11_SHORT", 
    "BADGE_12", 
    "BADGE_120", 
    "BADGE_120_DESCR", 
    "BADGE_121", 
    "BADGE_121_DESCR", 
    "BADGE_122", 
    "BADGE_122_DESCR", 
    "BADGE_123", 
    "BADGE_123_DESCR", 
    "BADGE_124", 
    "BADGE_124_DESCR", 
    "BADGE_125", 
    "BADGE_125_DESCR", 
    "BADGE_126", 
    "BADGE_126_DESCR", 
    "BADGE_127", 
    "BADGE_127_DESCR", 
    "BADGE_128", 
    "BADGE_128_DESCR", 
    "BADGE_129", 
    "BADGE_129_DESCR", 
    "BADGE_12_DESCR", 
    "BADGE_12_SHORT", 
    "BADGE_13", 
    "BADGE_130", 
    "BADGE_130_DESCR", 
    "BADGE_131", 
    "BADGE_131_DESCR", 
    "BADGE_132", 
    "BADGE_132_DESCR", 
    "BADGE_133", 
    "BADGE_133_DESCR", 
    "BADGE_134", 
    "BADGE_134_DESCR", 
    "BADGE_135", 
    "BADGE_135_DESCR", 
    "BADGE_136", 
    "BADGE_136_DESCR", 
    "BADGE_137", 
    "BADGE_137_DESCR", 
    "BADGE_138", 
    "BADGE_138_DESCR", 
    "BADGE_139", 
    "BADGE_139_DESCR", 
    "BADGE_13_DESCR", 
    "BADGE_13_SHORT", 
    "BADGE_14", 
    "BADGE_140", 
    "BADGE_140_DESCR", 
    "BADGE_141", 
    "BADGE_141_DESCR", 
    "BADGE_142", 
    "BADGE_142_DESCR", 
    "BADGE_143", 
    "BADGE_143_DESCR", 
    "BADGE_144", 
    "BADGE_144_DESCR", 
    "BADGE_145", 
    "BADGE_145_DESCR", 
    "BADGE_146", 
    "BADGE_146_DESCR", 
    "BADGE_147", 
    "BADGE_147_DESCR", 
    "BADGE_148", 
    "BADGE_148_DESCR", 
    "BADGE_149", 
    "BADGE_149_DESCR", 
    "BADGE_14_DESCR", 
    "BADGE_14_SHORT", 
    "BADGE_15", 
    "BADGE_150", 
    "BADGE_150_DESCR", 
    "BADGE_151", 
    "BADGE_151_DESCR", 
    "BADGE_152", 
    "BADGE_152_DESCR", 
    "BADGE_153", 
    "BADGE_153_DESCR", 
    "BADGE_154", 
    "BADGE_154_DESCR", 
    "BADGE_155", 
    "BADGE_155_DESCR", 
    "BADGE_156", 
    "BADGE_156_DESCR", 
    "BADGE_157", 
    "BADGE_157_DESCR", 
    "BADGE_158", 
    "BADGE_158_DESCR", 
    "BADGE_159", 
    "BADGE_159_DESCR", 
    "BADGE_15_DESCR", 
    "BADGE_15_SHORT", 
    "BADGE_16", 
    "BADGE_160", 
    "BADGE_160_DESCR", 
    "BADGE_161", 
    "BADGE_161_DESCR", 
    "BADGE_162", 
    "BADGE_162_DESCR", 
    "BADGE_163", 
    "BADGE_163_DESCR", 
    "BADGE_164", 
    "BADGE_164_DESCR", 
    "BADGE_165", 
    "BADGE_165_DESCR", 
    "BADGE_166", 
    "BADGE_166_DESCR", 
    "BADGE_167", 
    "BADGE_167_DESCR", 
    "BADGE_168", 
    "BADGE_168_DESCR", 
    "BADGE_169", 
    "BADGE_169_DESCR", 
    "BADGE_16_DESCR", 
    "BADGE_16_SHORT", 
    "BADGE_17", 
    "BADGE_170", 
    "BADGE_170_DESCR", 
    "BADGE_171", 
    "BADGE_171_DESCR", 
    "BADGE_172", 
    "BADGE_172_DESCR", 
    "BADGE_173", 
    "BADGE_173_DESCR", 
    "BADGE_174", 
    "BADGE_174_DESCR", 
    "BADGE_175", 
    "BADGE_175_DESCR", 
    "BADGE_176", 
    "BADGE_176_DESCR", 
    "BADGE_177", 
    "BADGE_177_DESCR", 
    "BADGE_178", 
    "BADGE_178_DESCR", 
    "BADGE_179", 
    "BADGE_179_DESCR", 
    "BADGE_17_DESCR", 
    "BADGE_17_SHORT", 
    "BADGE_18", 
    "BADGE_180", 
    "BADGE_180_DESCR", 
    "BADGE_181", 
    "BADGE_181_DESCR", 
    "BADGE_182", 
    "BADGE_182_DESCR", 
    "BADGE_183", 
    "BADGE_183_DESCR", 
    "BADGE_184", 
    "BADGE_184_DESCR", 
    "BADGE_185", 
    "BADGE_185_DESCR", 
    "BADGE_186", 
    "BADGE_186_DESCR", 
    "BADGE_187", 
    "BADGE_187_DESCR", 
    "BADGE_188", 
    "BADGE_188_DESCR", 
    "BADGE_189", 
    "BADGE_189_DESCR", 
    "BADGE_18_DESCR", 
    "BADGE_19", 
    "BADGE_190", 
    "BADGE_190_DESCR", 
    "BADGE_191", 
    "BADGE_191_DESCR", 
    "BADGE_192", 
    "BADGE_192_DESCR", 
    "BADGE_193", 
    "BADGE_193_DESCR", 
    "BADGE_194", 
    "BADGE_194_DESCR", 
    "BADGE_195", 
    "BADGE_195_DESCR", 
    "BADGE_196", 
    "BADGE_196_DESCR", 
    "BADGE_197", 
    "BADGE_197_DESCR", 
    "BADGE_198", 
    "BADGE_198_DESCR", 
    "BADGE_199", 
    "BADGE_199_DESCR", 
    "BADGE_19_DESCR", 
    "BADGE_1_DESCR", 
    "BADGE_2", 
    "BADGE_20", 
    "BADGE_200", 
    "BADGE_200_DESCR", 
    "BADGE_201", 
    "BADGE_201_DESCR", 
    "BADGE_202", 
    "BADGE_202_DESCR", 
    "BADGE_209", 
    "BADGE_209_DESCR", 
    "BADGE_20_DESCR", 
    "BADGE_21", 
    "BADGE_210", 
    "BADGE_210_DESCR", 
    "BADGE_211", 
    "BADGE_211_DESCR", 
    "BADGE_212", 
    "BADGE_212_DESCR", 
    "BADGE_213", 
    "BADGE_213_DESCR", 
    "BADGE_214", 
    "BADGE_214_DESCR", 
    "BADGE_215", 
    "BADGE_215_DESCR", 
    "BADGE_216", 
    "BADGE_216_DESCR", 
    "BADGE_217", 
    "BADGE_217_DESCR", 
    "BADGE_218", 
    "BADGE_218_DESCR", 
    "BADGE_219", 
    "BADGE_219_DESCR", 
    "BADGE_21_DESCR", 
    "BADGE_22", 
    "BADGE_220", 
    "BADGE_220_DESCR", 
    "BADGE_221", 
    "BADGE_221_DESCR", 
    "BADGE_222", 
    "BADGE_222_DESCR", 
    "BADGE_223", 
    "BADGE_223_DESCR", 
    "BADGE_224", 
    "BADGE_224_DESCR", 
    "BADGE_225", 
    "BADGE_225_DESCR", 
    "BADGE_226", 
    "BADGE_226_DESCR", 
    "BADGE_227", 
    "BADGE_227_DESCR", 
    "BADGE_228", 
    "BADGE_228_DESCR", 
    "BADGE_229"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE.badgeDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE.badgeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE.getShortName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE.longBadgeDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BadgesCollector__clear", 
    "_BadgesCollector__isNotReceivedPrefixBadges", 
    "_BadgesCollector__isNotReceivedSuffixBadge", 
    "_BadgesCollector__isReceivedPrefixBadges", 
    "_BadgesCollector__isSuffixAchivedBadge", 
    "_BadgesCollector__preprocessBadges", 
    "getNotReceivedPrefixBadges", 
    "getNotReceivedSuffixBadges", 
    "getReceivedPrefixBadges", 
    "getSuffixAchievedBadges", 
    "updateCollector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector._BadgesCollector__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector._BadgesCollector__isNotReceivedPrefixBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector._BadgesCollector__isNotReceivedSuffixBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector._BadgesCollector__isReceivedPrefixBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector._BadgesCollector__isSuffixAchivedBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector._BadgesCollector__preprocessBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector.getNotReceivedPrefixBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector.getNotReceivedSuffixBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector.getReceivedPrefixBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector.getSuffixAchievedBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector.updateCollector

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_BadgesPage__checkNewSuffixBadges", 
    "_BadgesPage__deselectNotSelectedBadge", 
    "_BadgesPage__onWotPlusUpdate", 
    "_BadgesPage__selectBadges", 
    "_BadgesPage__sentSuffixBadgesVO", 
    "_BadgesPage__updateBadges", 
    "_dispose", 
    "_populate", 
    "badgesController", 
    "itemsCache", 
    "lobbyContext", 
    "onBackClick", 
    "onDeselectBadge", 
    "onDeselectSuffixBadge", 
    "onSelectBadge", 
    "onSelectSuffixBadge", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BadgesPageMeta.BadgesPageMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._BadgesPage__checkNewSuffixBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._BadgesPage__deselectNotSelectedBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._BadgesPage__onWotPlusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._BadgesPage__selectBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._BadgesPage__sentSuffixBadgesVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._BadgesPage__updateBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage.onBackClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage.onDeselectBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage.onDeselectSuffixBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage.onSelectBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage.onSelectSuffixBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "as_setBadgeSuffixS", 
    "as_setNotReceivedBadgesS", 
    "as_setReceivedBadgesS", 
    "as_setSelectedBadgeS", 
    "as_setStaticDataS", 
    "onBackClick", 
    "onDeselectBadge", 
    "onDeselectSuffixBadge", 
    "onDummyButtonPress", 
    "onSelectBadge", 
    "onSelectSuffixBadge"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.as_setBadgeSuffixS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.as_setNotReceivedBadgesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.as_setReceivedBadgesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.as_setSelectedBadgeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.as_setStaticDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.onBackClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.onDeselectBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.onDeselectSuffixBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.onDummyButtonPress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.onSelectBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.onSelectSuffixBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.GLOBAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BADGE_PAGE_HAS_NEW_SUFFIX_BADGE", 
    "COLLECTIBLE_VEHICLE_PREVIEW_ENABLED", 
    "DOGTAGS_ENABLED", 
    "HANGAR_VEH_POST_PROGRESSION_PURCHASABLE", 
    "HAVE_NEW_ANIMATED_DOGTAG", 
    "HAVE_NEW_BADGE", 
    "HAVE_NEW_SUFFIX_BADGE", 
    "LOBBY_MENU_ITEM_MANUAL", 
    "MAY_PAWN_PERSONAL_MISSION", 
    "RESEARCH_VEH_POST_PROGRESSION_PURCHASABLE", 
    "UNLOCKED_3D_CUSTOMIZATION", 
    "VEH_POST_PROGRESSION_ENABLED", 
    "VISITED_ACHIEVEMENTS_FROM_NOTIFICATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getPrefix", 
    "getSuffix", 
    "onUpdated", 
    "select"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController.getPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController.getSuffix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ICONS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X232", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X550", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.LAST_BADGES_VISIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastBadgesVisit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.LAST_SELECTED_SUFFIX_BADGE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastSelectedSuffixBadgeID

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.getTutorialGlobalStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.makeBadgeVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (badge)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.makeSuffixBadgeVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (badge)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.BadgesPage.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController.getPrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController.getSuffix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.IBadgesController.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector.getNotReceivedSuffixBadges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector.getReceivedPrefixBadges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector.updateCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector.getNotReceivedPrefixBadges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector._BadgesCollector__preprocessBadges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector._BadgesCollector__isNotReceivedSuffixBadge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector._BadgesCollector__isReceivedPrefixBadges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector._BadgesCollector__isNotReceivedPrefixBadges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector._BadgesCollector__clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector.getSuffixAchievedBadges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesCollector._BadgesCollector__isSuffixAchivedBadge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.onSelectBadge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.as_setSelectedBadgeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.onDeselectBadge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.as_setReceivedBadgesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.as_setStaticDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.onDummyButtonPress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.onSelectSuffixBadge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.onDeselectSuffixBadge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.as_setNotReceivedBadgesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPageMeta.as_setBadgeSuffixS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **INHERITS** -> gui.Scaleform.daapi.view.meta.BadgesPageMeta.BadgesPageMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage.onSelectBadge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._BadgesPage__onWotPlusUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._BadgesPage__selectBadges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage.onSelectSuffixBadge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._BadgesPage__checkNewSuffixBadges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._BadgesPage__sentSuffixBadgesVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage.onDeselectBadge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._BadgesPage__updateBadges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage.onDeselectSuffixBadge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BadgesPage._BadgesPage__deselectNotSelectedBadge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE.longBadgeDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE.getShortName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE.badgeDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.BADGE.badgeName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.BadgesPage.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BadgesPage - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.BadgesPage - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.BadgesPage.ICONS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BadgesPage - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.BadgesPage - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.BadgesPage.GLOBAL_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)