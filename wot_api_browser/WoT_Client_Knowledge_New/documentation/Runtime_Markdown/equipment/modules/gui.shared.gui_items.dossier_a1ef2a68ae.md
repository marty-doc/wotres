# gui.shared.gui_items.dossier

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier
- **Objects:** 303
- **Updated:** 2026-12-02 11:16:36

## Objects

### gui.shared.gui_items.dossier

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "AccountDossier", 
    "ClubDossier", 
    "ClubMemberDossier", 
    "CrewValidator", 
    "DOSSIER_TYPE", 
    "Dict", 
    "FortDossier", 
    "GUIItem", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "List", 
    "MENU", 
    "Optional", 
    "Tankman", 
    "TankmanDossier", 
    "VehicleDossier", 
    "_Dossier", 
    "_SECONDS_IN_MINUTE", 
    "absolute_import", 
    "achievements", 
    "backport", 
    "dependency", 
    "division", 
    "dossiers2", 
    "dumpDossier", 
    "factories", 
    "getAchievementFactory", 
    "i18n", 
    "loadDossier", 
    "math", 
    "old_div", 
    "pickle", 
    "stats", 
    "tankmen", 
    "time_utils", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.AccountDossier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getDossierItem", 
    "_makeSeasonDossier", 
    "getGlobalRating", 
    "getRated7x7SeasonDossier", 
    "getRated7x7Seasons", 
    "itemsCache", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.AccountDossierStats"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.AccountDossier._getDossierItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.AccountDossier._makeSeasonDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.AccountDossier.getGlobalRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.AccountDossier.getRated7x7SeasonDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.AccountDossier.getRated7x7Seasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.AccountDossier.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.AccountDossier.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dossierCD, playerDBID, seasons)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.ClubDossier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getDossierItem", 
    "getClubDbID", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.ClubDossierStats"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.ClubDossier._getDossierItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ClubDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.ClubDossier.getClubDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ClubDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.ClubDossier.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ClubDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.ClubDossier.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dossierCD, clubDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ClubDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.ClubMemberDossier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getDossierItem", 
    "getClubDbID", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.ClubMemberDossierStats"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.ClubMemberDossier._getDossierItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ClubMemberDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.ClubMemberDossier.getClubDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ClubMemberDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.ClubMemberDossier.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ClubMemberDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.ClubMemberDossier.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dossierCD, clubDbID, memberDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ClubMemberDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.CrewValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_isTankmanOk", 
    "validateCrew", 
    "validateCrewSlot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.gui_items.dossier.CrewValidator._isTankmanOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.CrewValidator"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.CrewValidator.validateCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.CrewValidator"
}

**Additional Topics:** Crew and Skills, User Interface, Security and Validation

### gui.shared.gui_items.dossier.CrewValidator.validateCrewSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.CrewValidator"
}

**Additional Topics:** Crew and Skills, User Interface, Security and Validation

### gui.shared.gui_items.dossier.DOSSIER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACCOUNT", 
    "CLAN", 
    "CLUB", 
    "FORTIFIED_REGIONS", 
    "RATED7X7", 
    "TANKMAN", 
    "VEHICLE"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Dict"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.FortDossier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getDossierItem", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.FortDossierStats"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.FortDossier._getDossierItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.FortDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.FortDossier.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.FortDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.FortDossier.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dossierCD, playerDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.FortDossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.GUIItem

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

### gui.shared.gui_items.dossier.GUIItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.GUIItem.innationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.GUIItem.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.GUIItem.intCDO

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.GUIItem.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.GUIItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.GUIItem.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.GUIItem.nationName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.GUIItem.nationUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.GUIItem.strCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.IItemsCache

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

### gui.shared.gui_items.dossier.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.gui_items.dossier.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.shared.gui_items.dossier.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.shared.gui_items.dossier.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.gui_items.dossier.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.shared.gui_items.dossier.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.dossier.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.shared.gui_items.dossier.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.shared.gui_items.dossier.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.dossier.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.shared.gui_items.dossier.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.dossier.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.dossier.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.dossier.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.shared.gui_items.dossier.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.dossier.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Security and Validation

### gui.shared.gui_items.dossier.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.List"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.dossier.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.gui_items.dossier.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.dossier.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### gui.shared.gui_items.dossier.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.dossier.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.shared.gui_items.dossier.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.Tankman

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.ROLES

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman._Tankman__packSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman._buildSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman._buildSkillsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman._equippedSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.availableSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.bonusRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.bonusSlotsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.brotherhoodIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.buildBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.canHaveBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.canLearnSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.canUseSkillsInCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.dossier.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.dossier.Tankman.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.shared.gui_items.dossier.Tankman.dismissedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.efficiencyRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.freeSkillsNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.getExtensionLessIconWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.gui_items.dossier.Tankman.getFullUserNameWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.getNextLevelXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.getNextSkillXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.getPossibleSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.getPossibleSkillsByRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.dossier.Tankman.hasLowEfficiencyOnCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.dossier.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.hasSkillToLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.isDismissed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.isFemale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.isInPremiumTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.dossier.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.isInTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.dossier.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.dossier.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.isMaxRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.isMaxSkillEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.isSearchableByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.isUntrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.nativeTankRealRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.newSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.realRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.rebuildSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.rolesInNativeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.dossier.Tankman.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.setBrotherhoodActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.setCombinedRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combinedRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.skillAlreadyLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.skillIsInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.skillRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.skillsEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.skillsInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.skillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.skillsMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.Tankman.updateBonusesFromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.dossier.Tankman.vehicleBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.dossier.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles

### gui.shared.gui_items.dossier.Tankman.vehicleInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.dossier.Tankman.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.dossier.Tankman.vehicleNativeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.dossier.Tankman.vehicleSlotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.dossier.TankmanDossier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "PREMIUM_TANK_DEFAULT_CREW_XP_FACTOR", 
    "_TankmanDossier__formatValueForUI", 
    "_TankmanDossier__getBattlesLeftOnPremiumVehicle", 
    "_TankmanDossier__getCurrentSkillIcon", 
    "_TankmanDossier__getNextSkillBattlesLeft", 
    "_TankmanDossier__isNewSkillReady", 
    "_TankmanDossier__packStat", 
    "_TankmanDossier__packWotPlus", 
    "_getDossierItem", 
    "_getStudyingBlock", 
    "_wotPlusCtrl", 
    "getAvgXP", 
    "getBattlesCount", 
    "getStats", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.TankmanDossierStats"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__formatValueForUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__getBattlesLeftOnPremiumVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Store and Purchases

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__getCurrentSkillIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__getNextSkillBattlesLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__isNewSkillReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__packStat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__packWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier._getDossierItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier._getStudyingBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier.getAvgXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.TankmanDossier.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanCompDescr, dossierCD, extDossierDump)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.VehicleDossier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getDossierItem", 
    "getCompactDescriptor", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.VehicleDossierStats"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.VehicleDossier._getDossierItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.VehicleDossier"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.VehicleDossier.getCompactDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.VehicleDossier"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.shared.gui_items.dossier.VehicleDossier.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.VehicleDossier"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier.VehicleDossier.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dossierCD, vehTypeCD, playerDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.VehicleDossier"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.dossier._Dossier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_dossier", 
    "_dossierType", 
    "_playerDBID", 
    "getBlock", 
    "getDossierDescr", 
    "getDossierType", 
    "getPlayerDBID", 
    "getRecordValue", 
    "isCurrentUser", 
    "isInRoaming", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier._Dossier.getBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blockName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier._Dossier.getDossierDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier._Dossier.getDossierType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier._Dossier.getPlayerDBID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier._Dossier.getRecordValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blockName, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier._Dossier.isCurrentUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier._Dossier.isInRoaming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier._SECONDS_IN_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.dumpDossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.getAchievementFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.loadDossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dumpData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.dossier.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.gui_items.dossier - **IMPORTS** -> gui.shared.gui_items.dossier.achievements (Runtime module namespace reference)
- gui.shared.gui_items.dossier.GUIItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.dossier - **IMPORTS** -> dossiers2 (Runtime module namespace reference)
- gui.shared.gui_items.dossier.FortDossier - **INHERITS** -> gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.dossier.FortDossier - **INHERITS** -> gui.shared.gui_items.dossier.stats.FortDossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.FortDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.FortDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.FortDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.FortDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.dossier.FortDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.FortDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.dossier.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.shared.gui_items.dossier.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.shared.gui_items.dossier.List - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.List._gorg (Runtime class dictionary)
- gui.shared.gui_items.dossier - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.gui_items.dossier.CrewValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.CrewValidator - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.CrewValidator._isTankmanOk (Runtime class dictionary)
- gui.shared.gui_items.dossier.CrewValidator - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.CrewValidator.validateCrewSlot (Runtime class dictionary)
- gui.shared.gui_items.dossier.CrewValidator - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.CrewValidator.validateCrew (Runtime class dictionary)
- gui.shared.gui_items.dossier - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.dossier.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.gui_items.dossier.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubDossier - **INHERITS** -> gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.dossier.ClubDossier - **INHERITS** -> gui.shared.gui_items.dossier.stats.ClubDossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.ClubDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ClubDossier.getClubDbID (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ClubDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ClubDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ClubDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.dossier - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- gui.shared.gui_items.dossier.VehicleDossier - **INHERITS** -> gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.dossier.VehicleDossier - **INHERITS** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.VehicleDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.VehicleDossier.getCompactDescriptor (Runtime class dictionary)
- gui.shared.gui_items.dossier.VehicleDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.VehicleDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.VehicleDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.VehicleDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.dossier.VehicleDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.VehicleDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.skillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.isRestorable (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.isInNativeTank (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.hasNewSkill (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.getVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.skin (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.combinedRoles (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.vehicleDescr (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.iconRank (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.firstUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.loreDescription (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.isInSkin (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.role (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.nationID (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.getDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.skinID (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.lastUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.freeSkills (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.isUntrained (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.roles (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.skillRoles (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.skills (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.skillsInProgress (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman._equippedSkinID (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.invID (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.roleLevel (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.isSearchableByName (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.ROLES (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.availableSkills (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.rankUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.skillsLevels (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.isInTank (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.dismissedAt (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.descriptor (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.canLearnSkills (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.newSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.getKpi (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.isDismissed (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman._buildSkills (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.bonusRoles (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.vehicleInvID (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.rebuildSkills (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.realRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.roleUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.icon (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.bonusSkills (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.skillsMap (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.isFemale (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.fullUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.Tankman.earnedSkills (Runtime property descriptor)
- gui.shared.gui_items.dossier.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.dossier.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.dossier.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.dossier.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.dossier.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.dossier.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.dossier.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier._Dossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier._Dossier.getPlayerDBID (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier._Dossier.isCurrentUser (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier._Dossier.getDossierType (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier._Dossier.getDossierDescr (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier._Dossier.isInRoaming (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier._Dossier.getRecordValue (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier._Dossier.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier - **IMPORTS** -> gui.shared.gui_items.dossier.stats (Runtime module namespace reference)
- gui.shared.gui_items.dossier - **IMPORTS** -> gui.shared.gui_items.dossier.factories (Runtime module namespace reference)
- gui.shared.gui_items.dossier.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.header_level (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.browser_customtitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.nations (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.tank_params (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.datetime_months_full (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.contextmenu (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.tankmen (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.internetProviderTariff (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.denunciation (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.datetime_months (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.classesShort (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.loading_battletypes (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.internetProviderName (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.levels_roman (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.levels (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.datetime_months_short (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.header_vehicletype (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.dossier.AccountDossier - **INHERITS** -> gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.dossier.AccountDossier - **INHERITS** -> gui.shared.gui_items.dossier.stats.AccountDossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.AccountDossier.getGlobalRating (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.AccountDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.AccountDossier._makeSeasonDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.AccountDossier.getRated7x7Seasons (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.AccountDossier.getRated7x7SeasonDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.AccountDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.AccountDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubMemberDossier - **INHERITS** -> gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.dossier.ClubMemberDossier - **INHERITS** -> gui.shared.gui_items.dossier.stats.ClubMemberDossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.ClubMemberDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ClubMemberDossier.getClubDbID (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubMemberDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ClubMemberDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubMemberDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ClubMemberDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubMemberDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.ClubMemberDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.dossier - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.dossier - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.dossier.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.dossier.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.shared.gui_items.dossier.Dict - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.Dict._gorg (Runtime class dictionary)
- gui.shared.gui_items.dossier - **IMPORTS** -> math (Runtime module namespace reference)
- gui.shared.gui_items.dossier.TankmanDossier - **INHERITS** -> gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.dossier.TankmanDossier - **INHERITS** -> gui.shared.gui_items.dossier.stats.TankmanDossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__formatValueForUI (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__getBattlesLeftOnPremiumVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier.getStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__packWotPlus (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__getNextSkillBattlesLeft (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__packStat (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__getCurrentSkillIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier.getAvgXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__isNewSkillReady (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier._getStudyingBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.TankmanDossier.pack (Runtime class dictionary)