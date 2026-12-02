# gui.shared.gui_items.badge

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.badge
- **Objects:** 131
- **Updated:** 2026-12-02 11:16:33

## Objects

### gui.shared.gui_items.badge

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/badge.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AccountSettings", 
    "BADGE", 
    "BADGES_BLOCK", 
    "BADGES_ICONS", 
    "Badge", 
    "BadgeLayouts", 
    "BadgeTypes", 
    "CONST_CONTAINER", 
    "CUSTOM_LOGIC_KEY", 
    "GUIItem", 
    "IRTSBattlesController", 
    "LAST_BADGES_VISIT", 
    "R", 
    "RTSBadge", 
    "absolute_import", 
    "backport", 
    "cmp", 
    "dependency", 
    "getAwardBadgeIconPath", 
    "getBadgeHighlightIconPath", 
    "getBadgeIconPath", 
    "i18n", 
    "re", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.shared.gui_items.badge.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.shared.gui_items.badge.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.shared.gui_items.badge.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.gui_items.badge.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.badge.BADGE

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

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.BADGE.badgeDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.BADGE"
}

**Additional Topics:** User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.badge.BADGE.badgeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.BADGE"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.BADGE.getShortName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.BADGE"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.BADGE.longBadgeDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.BADGE"
}

**Additional Topics:** User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.badge.BADGES_BLOCK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

playerBadges

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.BADGES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_Badge__checkLayout", 
    "_Badge__checkType", 
    "_Badge__getIconPath", 
    "_compare", 
    "achievedAt", 
    "badgeID", 
    "data", 
    "getAwardBadgeIcon", 
    "getBadgeClass", 
    "getBadgeIDFromIconPath", 
    "getBadgeVO", 
    "getBigIcon", 
    "getBigIconById", 
    "getDynamicContent", 
    "getHighlightIcon", 
    "getHugeIcon", 
    "getIconPostfix", 
    "getIconX110", 
    "getIconX320", 
    "getLongUserDescription", 
    "getName", 
    "getShortUserName", 
    "getSmallIcon", 
    "getSmallIconById", 
    "getSuffixSmallIcon", 
    "getSuffixSmallIconByID", 
    "getThumbnailIcon", 
    "getUserDescription", 
    "getUserName", 
    "getWeight", 
    "group", 
    "hasDynamicContent", 
    "isAchievable", 
    "isAchieved", 
    "isCollapsible", 
    "isNew", 
    "isObsolete", 
    "isPrefixLayout", 
    "isSelected", 
    "isSuffixLayout", 
    "isTemporary", 
    "isVisibleAsAchievable", 
    "showCongratsView"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge._Badge__checkLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badgeLayout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge._Badge__checkType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badgeType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge._Badge__getIconPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.gui_items.badge.Badge._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getBadgeClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getBadgeIDFromIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (iconPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.gui_items.badge.Badge.getBadgeVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getBigIconById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getDynamicContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getHugeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getIconPostfix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getIconX110

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getIconX320

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getLongUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getShortUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getSmallIconById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getSuffixSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getSuffixSmallIconByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getThumbnailIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.getWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.hasDynamicContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.isCollapsible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.isNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.isObsolete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.isPrefixLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.isSuffixLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.Badge.isVisibleAsAchievable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.Badge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.BadgeLayouts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "PREFIX", 
    "SUFFIX"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.BadgeTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COLLAPSIBLE", 
    "OBSOLETE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.CUSTOM_LOGIC_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customLogicImpl

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.GUIItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_compare", 
    "_intCD", 
    "_strCD", 
    "innationID", 
    "intCD", 
    "intCDO", 
    "itemTypeID", 
    "itemTypeName", 
    "itemsFactory", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "strCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.GUIItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.GUIItem.innationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.GUIItem.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.GUIItem.intCDO

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.GUIItem.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.GUIItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.GUIItem.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.GUIItem.nationName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.GUIItem.nationUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.GUIItem.strCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.badge.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.IRTSBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isVisible"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.badge.IRTSBattlesController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.IRTSBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.badge.LAST_BADGES_VISIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastBadgesVisit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.shared.gui_items.badge.RTSBadge

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_rtsController", 
    "isVisibleAsAchievable"
  ], 
  "bases": [
    "gui.shared.gui_items.badge.Badge"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.RTSBadge.isVisibleAsAchievable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.badge.RTSBadge"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.badge.getAwardBadgeIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (size, badgeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.gui_items.badge.getBadgeHighlightIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.gui_items.badge.getBadgeIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (size, badgeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface

## Relationships

- gui.shared.gui_items.badge.IRTSBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.badge.IRTSBattlesController - **DECLARES_METHOD** -> gui.shared.gui_items.badge.IRTSBattlesController.isVisible (Runtime class dictionary)
- gui.shared.gui_items.badge - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.badge.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.convert (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.badge.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.badge.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.badge - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.badge.GUIItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.badge.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.badge.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.badge.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.badge.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.badge.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.badge.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.badge.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem - **DECLARES_METHOD** -> gui.shared.gui_items.badge.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.badge.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.badge.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.badge.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.badge.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.badge.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.badge.BADGE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.badge.BADGE - **DECLARES_METHOD** -> gui.shared.gui_items.badge.BADGE.longBadgeDescriptor (Runtime class dictionary)
- gui.shared.gui_items.badge.BADGE - **DECLARES_METHOD** -> gui.shared.gui_items.badge.BADGE.getShortName (Runtime class dictionary)
- gui.shared.gui_items.badge.BADGE - **DECLARES_METHOD** -> gui.shared.gui_items.badge.BADGE.badgeDescriptor (Runtime class dictionary)
- gui.shared.gui_items.badge.BADGE - **DECLARES_METHOD** -> gui.shared.gui_items.badge.BADGE.badgeName (Runtime class dictionary)
- gui.shared.gui_items.badge.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.badge.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.badge.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.gui_items.badge.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.badge.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.gui_items.badge.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.badge.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.gui_items.badge.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.badge.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.gui_items.badge.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.badge.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.gui_items.badge.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.badge.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.gui_items.badge - **IMPORTS** -> re (Runtime module namespace reference)
- gui.shared.gui_items.badge.Badge - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getThumbnailIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getBadgeVO (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.isNew (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getBigIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.isPrefixLayout (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge._Badge__checkLayout (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getSmallIconById (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.isObsolete (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getIconPostfix (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getWeight (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.isSuffixLayout (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getName (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.hasDynamicContent (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge._Badge__checkType (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge._Badge__getIconPath (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getLongUserDescription (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getBadgeIDFromIconPath (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getSuffixSmallIconByID (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getUserName (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getHighlightIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge._compare (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getHugeIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.isCollapsible (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getSuffixSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getShortUserName (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.isVisibleAsAchievable (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getIconX320 (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getBigIconById (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getIconX110 (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getBadgeClass (Runtime class dictionary)
- gui.shared.gui_items.badge.Badge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.Badge.getDynamicContent (Runtime class dictionary)
- gui.shared.gui_items.badge.BadgeTypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.badge.RTSBadge - **INHERITS** -> gui.shared.gui_items.badge.Badge (Runtime class __bases__)
- gui.shared.gui_items.badge.RTSBadge - **DECLARES_METHOD** -> gui.shared.gui_items.badge.RTSBadge.isVisibleAsAchievable (Runtime class dictionary)
- gui.shared.gui_items.badge - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.badge - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.badge.BadgeLayouts - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.badge.BADGES_ICONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)