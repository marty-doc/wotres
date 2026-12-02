# gui.battle_results.progress.research

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.progress.research
- **Objects:** 78
- **Updated:** 2026-12-02 11:04:38

## Objects

### gui.battle_results.progress.research

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/progress/research.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "MIN_BATTLES_TO_SHOW_PROGRESS", 
    "ModuleProgress", 
    "NO_CREW_SKIN_ID", 
    "NPS", 
    "Tankman", 
    "TankmanProgress", 
    "VehicleProgress", 
    "VehicleProgressHelper", 
    "dependency", 
    "g_techTreeDP", 
    "math", 
    "namedtuple", 
    "tankmen"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.research.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.research.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.research.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.research.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.battle_results.progress.research.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.research.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.progress.research.MIN_BATTLES_TO_SHOW_PROGRESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.ModuleProgress

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ModuleProgress(item, unlockProps)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "item", 
    "unlockProps"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.ModuleProgress._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ModuleProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.ModuleProgress._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ModuleProgress object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ModuleProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.ModuleProgress._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ModuleProgress object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.ModuleProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.ModuleProgress.item

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.ModuleProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.ModuleProgress.unlockProps

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.ModuleProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.NO_CREW_SKIN_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.NPS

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.TankmanProgress

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TankmanProgress(tman, newSkillEarned, bonusSkillsAmount, avgBattles2NewSkill, skin)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "avgBattles2NewSkill", 
    "bonusSkillsAmount", 
    "newSkillEarned", 
    "skin", 
    "tman"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.TankmanProgress._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.TankmanProgress._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TankmanProgress object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.TankmanProgress._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TankmanProgress object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.TankmanProgress.avgBattles2NewSkill

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.TankmanProgress.bonusSkillsAmount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.TankmanProgress.newSkillEarned

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.TankmanProgress.skin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.TankmanProgress.tman

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.VehicleProgress

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleProgress(item, unlockProps, avgBattles2Unlock)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "avgBattles2Unlock", 
    "item", 
    "unlockProps"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.VehicleProgress._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.VehicleProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.VehicleProgress._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleProgress object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.VehicleProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.VehicleProgress._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleProgress object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.VehicleProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.VehicleProgress.avgBattles2Unlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.VehicleProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.VehicleProgress.item

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.VehicleProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.VehicleProgress.unlockProps

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.VehicleProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.VehicleProgressHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleProgressHelper__avgVehicleXp", 
    "_VehicleProgressHelper__getAvgBattles2NewSkill", 
    "_VehicleProgressHelper__getAvgBattles2Unlock", 
    "_VehicleProgressHelper__getBonusSkillsAmount", 
    "_VehicleProgressHelper__unlocks", 
    "_VehicleProgressHelper__vehTypeCompDescr", 
    "_VehicleProgressHelper__vehicle", 
    "_VehicleProgressHelper__vehicleXp", 
    "_getAvgVehicleXp", 
    "_itemsCache", 
    "_lobbyContext", 
    "clear", 
    "getNewSkilledTankmen", 
    "getReady2UnlockItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2NewSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avgTmanXp, tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.VehicleProgressHelper._VehicleProgressHelper__getBonusSkillsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanToCheck, skillsCountBefore, skillsCountAfter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.research.VehicleProgressHelper._getAvgVehicleXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.VehicleProgressHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.VehicleProgressHelper.getNewSkilledTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmenXps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_results.progress.research.VehicleProgressHelper.getReady2UnlockItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleBattleXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.battle_results.progress.research.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- gui.battle_results.progress.research.VehicleProgress - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.progress.research.VehicleProgress - **DECLARES_METHOD** -> gui.battle_results.progress.research.VehicleProgress._replace (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgress - **DECLARES_METHOD** -> gui.battle_results.progress.research.VehicleProgress._make (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.VehicleProgress.item (Runtime property descriptor)
- gui.battle_results.progress.research.VehicleProgress - **DECLARES_METHOD** -> gui.battle_results.progress.research.VehicleProgress._asdict (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.VehicleProgress.avgBattles2Unlock (Runtime property descriptor)
- gui.battle_results.progress.research.VehicleProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.VehicleProgress.unlockProps (Runtime property descriptor)
- gui.battle_results.progress.research - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.battle_results.progress.research.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.progress.research.ModuleProgress - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.progress.research.ModuleProgress - **DECLARES_METHOD** -> gui.battle_results.progress.research.ModuleProgress._replace (Runtime class dictionary)
- gui.battle_results.progress.research.ModuleProgress - **DECLARES_METHOD** -> gui.battle_results.progress.research.ModuleProgress._make (Runtime class dictionary)
- gui.battle_results.progress.research.ModuleProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.ModuleProgress.item (Runtime property descriptor)
- gui.battle_results.progress.research.ModuleProgress - **DECLARES_METHOD** -> gui.battle_results.progress.research.ModuleProgress._asdict (Runtime class dictionary)
- gui.battle_results.progress.research.ModuleProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.ModuleProgress.unlockProps (Runtime property descriptor)
- gui.battle_results.progress.research - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.progress.research.TankmanProgress - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.progress.research.TankmanProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.TankmanProgress.newSkillEarned (Runtime property descriptor)
- gui.battle_results.progress.research.TankmanProgress - **DECLARES_METHOD** -> gui.battle_results.progress.research.TankmanProgress._make (Runtime class dictionary)
- gui.battle_results.progress.research.TankmanProgress - **DECLARES_METHOD** -> gui.battle_results.progress.research.TankmanProgress._replace (Runtime class dictionary)
- gui.battle_results.progress.research.TankmanProgress - **DECLARES_METHOD** -> gui.battle_results.progress.research.TankmanProgress._asdict (Runtime class dictionary)
- gui.battle_results.progress.research.TankmanProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.TankmanProgress.skin (Runtime property descriptor)
- gui.battle_results.progress.research.TankmanProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.TankmanProgress.bonusSkillsAmount (Runtime property descriptor)
- gui.battle_results.progress.research.TankmanProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.TankmanProgress.avgBattles2NewSkill (Runtime property descriptor)
- gui.battle_results.progress.research.TankmanProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.TankmanProgress.tman (Runtime property descriptor)
- gui.battle_results.progress.research.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.progress.research.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.progress.research.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.progress.research.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.progress.research.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.progress.research.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.progress.research.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.progress.research.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.progress.research.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.progress.research.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.progress.research.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.progress.research.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.progress.research.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.progress.research.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.research.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.research.VehicleProgressHelper.getNewSkilledTankmen (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.research.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2Unlock (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.research.VehicleProgressHelper._getAvgVehicleXp (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.research.VehicleProgressHelper.clear (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.research.VehicleProgressHelper.getReady2UnlockItems (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.research.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2NewSkill (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.research.VehicleProgressHelper._VehicleProgressHelper__getBonusSkillsAmount (Runtime class dictionary)
- gui.battle_results.progress.research - **IMPORTS** -> gui.shared.gui_items.Tankman (Runtime module namespace reference)
- gui.battle_results.progress.research - **IMPORTS** -> math (Runtime module namespace reference)