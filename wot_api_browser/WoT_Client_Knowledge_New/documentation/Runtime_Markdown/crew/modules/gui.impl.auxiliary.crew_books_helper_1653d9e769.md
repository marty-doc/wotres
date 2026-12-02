# gui.impl.auxiliary.crew_books_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.auxiliary.crew_books_helper
- **Objects:** 137
- **Updated:** 2026-12-02 11:06:02

## Objects

### gui.impl.auxiliary.crew_books_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/auxiliary/crew_books_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CREW_BOOKS_VIEWED", 
    "CREW_BOOK_RARITY", 
    "Enum", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "INDICES", 
    "MAX_SKILL_VIEW_COUNT", 
    "MIN_ROLE_LEVEL", 
    "NONE_INDEX", 
    "_CrewBooksViewedCache", 
    "_g_crewBooksViewedCache", 
    "absolute_import", 
    "crewBooksViewedCache", 
    "defaultdict", 
    "descriptor", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "iteritems", 
    "itervalues", 
    "tankmen"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.auxiliary.crew_books_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.auxiliary.crew_books_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.auxiliary.crew_books_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.auxiliary.crew_books_helper.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.CREW_BOOKS_VIEWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

crew_books_viewed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper.CREW_BOOK_RARITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.crew_books_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.auxiliary.crew_books_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.crew_books_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.crew_books_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.auxiliary.crew_books_helper.MAX_SKILL_VIEW_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper.MIN_ROLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.NONE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "STATE", 
    "_CrewBooksViewedCache__getNationID", 
    "_CrewBooksViewedCache__onCacheResync", 
    "_CrewBooksViewedCache__onDisconnected", 
    "_CrewBooksViewedCache__setBooksCount", 
    "_CrewBooksViewedCache__syncOwnedItems", 
    "_itemsCache", 
    "_lobbyContext", 
    "_setState", 
    "addViewedItems", 
    "crewBooksAmount", 
    "destroy", 
    "haveNewCrewBooks", 
    "isCrewBookAvailable", 
    "newCrewBooksAmount", 
    "onCrewBooksUpdated", 
    "rewardBookId", 
    "userLogin", 
    "xppToConvert"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache._CrewBooksViewedCache__getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache._CrewBooksViewedCache__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache._CrewBooksViewedCache__onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache._CrewBooksViewedCache__setBooksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bookType, nationID, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache._CrewBooksViewedCache__syncOwnedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache._setState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.addViewedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.crewBooksAmount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.haveNewCrewBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.isCrewBookAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.newCrewBooksAmount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.onCrewBooksUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.rewardBookId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.userLogin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.xppToConvert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper._g_crewBooksViewedCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_CrewBooksViewedCache__booksCountByNation", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_CrewBooksViewedCache__viewedItems", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_CrewBooksViewedCache__userLogin", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_CrewBooksViewedCache__state", 
      "type": "gui.impl.auxiliary.crew_books_helper.STATE"
    }
  ], 
  "class": "gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper.crewBooksViewedCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.auxiliary.crew_books_helper.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.crew_books_helper.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.descriptor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (class_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### gui.impl.auxiliary.crew_books_helper.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.auxiliary.crew_books_helper.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.auxiliary.crew_books_helper.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.auxiliary.crew_books_helper.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.auxiliary.crew_books_helper.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.auxiliary.crew_books_helper.defaultdict - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.defaultdict.copy (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache._CrewBooksViewedCache__syncOwnedItems (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.rewardBookId (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.xppToConvert (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.STATE (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.onCrewBooksUpdated (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache._CrewBooksViewedCache__setBooksCount (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_PROPERTY** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.crewBooksAmount (Runtime property descriptor)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache._CrewBooksViewedCache__onDisconnected (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache._CrewBooksViewedCache__getNationID (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.haveNewCrewBooks (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_PROPERTY** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.userLogin (Runtime property descriptor)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache._setState (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache._CrewBooksViewedCache__onCacheResync (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_PROPERTY** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.isCrewBookAvailable (Runtime property descriptor)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.destroy (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_PROPERTY** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.newCrewBooksAmount (Runtime property descriptor)
- gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache.addViewedItems (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.crew_books_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.auxiliary.crew_books_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.auxiliary.crew_books_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.auxiliary.crew_books_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.auxiliary.crew_books_helper.IItemsCache.items (Runtime property descriptor)
- gui.impl.auxiliary.crew_books_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.auxiliary.crew_books_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.auxiliary.crew_books_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.IItemsCache.update (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.IItemsCache.fini (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.IItemsCache.init (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.update (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.auxiliary.crew_books_helper.ILobbyContext - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.impl.auxiliary.crew_books_helper - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.auxiliary.crew_books_helper.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.crew_books_helper.Enum - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.Enum._member_type_ (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.Enum - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.Enum._convert (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.impl.auxiliary.crew_books_helper._CrewBooksViewedCache (Instance found in module global namespace)
- gui.impl.auxiliary.crew_books_helper - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.auxiliary.crew_books_helper.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.crew_books_helper - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.convert (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.auxiliary.crew_books_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.auxiliary.crew_books_helper.AccountSettings.setSessionSettings (Runtime class dictionary)