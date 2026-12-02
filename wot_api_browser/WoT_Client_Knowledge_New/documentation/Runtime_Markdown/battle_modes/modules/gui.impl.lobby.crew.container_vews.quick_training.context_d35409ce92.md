# gui.impl.lobby.crew.container_vews.quick_training.context

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.quick_training.context
- **Objects:** 184
- **Updated:** 2026-12-02 11:11:21

## Objects

### gui.impl.lobby.crew.container_vews.quick_training.context

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CREW_BOOK_RARITY", 
    "CREW_TIPS", 
    "CrewConstants", 
    "FreeXpStepperCalculator", 
    "GUI_ITEM_TYPE", 
    "ILobbyContext", 
    "MAX_SKILLS_EFFICIENCY", 
    "MAX_SKILL_LEVEL", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "QuickTrainingSelectionData", 
    "QuickTrainingViewContext", 
    "REQ_CRITERIA", 
    "SkillLvlFormatter", 
    "TRAINING_TIPS", 
    "TankmanAutoselector", 
    "TankmanContext", 
    "crewBooksViewedCache", 
    "dependency", 
    "first", 
    "quickEarnTmanSkills", 
    "sortItems", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.CREW_BOOK_RARITY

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.CrewConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DONT_SHOW_LEVEL", 
    "MAX_BONUS_SKILLS_AMOUNT", 
    "MAX_FULL_SKILLS_FOR_DISCOUNT", 
    "MAX_MAJOR_SKILLS_AMOUNT", 
    "NEW_SKILL", 
    "NO_TANKMAN", 
    "SKILL_EFFICIENCY_MAX_LEVEL", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MAX_LEVEL", 
    "SKILL_MIN_LEVEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.CrewConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.CrewConstants"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_FreeXpStepperCalculator__convertToFreeXp", 
    "_countResultAndConvertToFreeXp", 
    "getLevelDownXpCost", 
    "getLevelUpXpCost", 
    "getMaxPossibleValue", 
    "getSkillDownXpCost", 
    "getSkillUpXpCost", 
    "itemsCache", 
    "setAquiringPersonalXp", 
    "setCurrentTankman", 
    "setInitialPossibleValues", 
    "setManualInputPossibleValues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator._FreeXpStepperCalculator__convertToFreeXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator._countResultAndConvertToFreeXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getLevelDownXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getLevelUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getMaxPossibleValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getSkillDownXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getSkillUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setAquiringPersonalXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setCurrentTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setInitialPossibleValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setManualInputPossibleValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, possibleCount, possibleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Controls and Input

### gui.impl.lobby.crew.container_vews.quick_training.context.GUI_ITEM_TYPE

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.MAX_SKILLS_EFFICIENCY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.NO_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.NO_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_aquiringCommonXp", 
    "_aquiringPersonalXp", 
    "_freeXP", 
    "_preSelectedBookId", 
    "_preSelectedCommonXp", 
    "_preSelectedFreeXp", 
    "_preSelectedPersonalXp", 
    "_selectedBooks", 
    "books", 
    "clear", 
    "clearPreSelected", 
    "freeXp", 
    "getAcquiringBooksXpValues", 
    "getAllAquiringBooksXpValue", 
    "getBookCountById", 
    "getPersonalBookId", 
    "hasAnyBook", 
    "hasCommonBook", 
    "hasPersonalBook", 
    "isBookPreSelecteed", 
    "preSelectedFreeXp", 
    "setBook", 
    "setFreeXpFromPreSelected", 
    "setPreSelectedBook", 
    "setPreSelectedFreeXp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.books

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.clearPreSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.freeXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getAcquiringBooksXpValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getAllAquiringBooksXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getBookCountById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bookId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getPersonalBookId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.hasAnyBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.hasCommonBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.hasPersonalBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.isBookPreSelecteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bookId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.preSelectedFreeXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, book, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setFreeXpFromPreSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setPreSelectedBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, book)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setPreSelectedFreeXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, freeXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "_QuickTrainingViewContext__getComputableFreeXpValue", 
    "_QuickTrainingViewContext__getCrewBooks", 
    "_QuickTrainingViewContext__getCurrentVehicle", 
    "_QuickTrainingViewContext__setInitialCrewProperties", 
    "_QuickTrainingViewContext__updateWithNewTankman", 
    "accountMaxedTankmenCount", 
    "alreadyMaxedTankmanName", 
    "canCrewSelectBook", 
    "canCrewSelectFreeXp", 
    "canCrewSelectPersonalBook", 
    "canCurrentTankmanUseFreeXp", 
    "canCurrentTankmanUseMorePersonalBook", 
    "canCurrentTankmanUsePersonalBook", 
    "crew", 
    "crewBooks", 
    "crewTip", 
    "getAcquiringFreeXpValue", 
    "getPossibleCrewSkillsAndEfficiencies", 
    "hasCrewLowTrainedTman", 
    "hasCrewMaxedTman", 
    "hasCrewUntrainedTman", 
    "hasCurrTmanMaxSkillsEfficiency", 
    "hiddenShopItems", 
    "isAllCrewMaxTrained", 
    "isCurrTmanMaxTrained", 
    "isFullCrew", 
    "isMentoringLicenseEnabled", 
    "isSingleTankman", 
    "lobbyContext", 
    "maxPossibleXpCount", 
    "possibleMaxedTankmanName", 
    "postProgressionXp", 
    "rewardBook", 
    "selection", 
    "slotIdx", 
    "stepper", 
    "update", 
    "updateBooks", 
    "updateOnFreeXpGlobalChange", 
    "updateOnGlobalSync", 
    "updatePossibleCrewState", 
    "vehicle", 
    "vehicleID", 
    "willAllTmenGainMaxXp", 
    "willAnyTmanBeMaxed", 
    "xpConversionDiscount", 
    "xpDefaultConversionRate", 
    "xpDiscountConversionRate"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.TankmanContext"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__getComputableFreeXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__getCrewBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__getCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__setInitialCrewProperties

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__updateWithNewTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.accountMaxedTankmenCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.alreadyMaxedTankmanName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCrewSelectBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCrewSelectFreeXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCrewSelectPersonalBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCurrentTankmanUseFreeXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCurrentTankmanUseMorePersonalBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCurrentTankmanUsePersonalBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.crewBooks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.crewTip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.getAcquiringFreeXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.getPossibleCrewSkillsAndEfficiencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** Crew and Skills, User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCrewLowTrainedTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCrewMaxedTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCrewUntrainedTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCurrTmanMaxSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** Crew and Skills, User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hiddenShopItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isAllCrewMaxTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isCurrTmanMaxTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isFullCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isMentoringLicenseEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isSingleTankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.maxPossibleXpCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.possibleMaxedTankmanName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.postProgressionXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.rewardBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.selection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.slotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.stepper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updateBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updateOnFreeXpGlobalChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updateOnGlobalSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updatePossibleCrewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.vehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.willAllTmenGainMaxXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.willAnyTmanBeMaxed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.xpConversionDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.xpDefaultConversionRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.xpDiscountConversionRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Crew and Skills, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "MAX_FRACTION", 
    "MIN_FRACTION", 
    "NDIG", 
    "_SkillLvlFormatter__lvlCost", 
    "_SkillLvlFormatter__residual", 
    "_SkillLvlFormatter__skillLvl", 
    "_cmp", 
    "formatLvl", 
    "formattedSkillLvl", 
    "intSkillLvl", 
    "isSkillLvl", 
    "lvlCostXp", 
    "makeRealLvl", 
    "realSkillLvl", 
    "residualXp", 
    "roundLvl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.formatLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.formattedSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.intSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.isSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.lvlCostXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.makeRealLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.realSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.residualXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.roundLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (realNumber, ndig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.TRAINING_TIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL_FULL_TRAINED", 
    "FULL_TRAINED_FEW_MEMBERS", 
    "FULL_TRAINED_PERSONAL", 
    "LOW_PE_CREW", 
    "LOW_PE_NOT_FULL_CREW", 
    "LOW_PE_NOT_TRAINED_CREW", 
    "LOW_PE_NOT_TRAINED_NOT_FULL_CREW", 
    "LOW_PE_TIPS_PERSONAL", 
    "NOT_FULL_AND_NOT_TRAINED_CREW", 
    "NOT_FULL_CREW", 
    "NOT_TRAINED_THIS_VEHICLE", 
    "WILL_FULL_TRAINED_CREW", 
    "WILL_FULL_TRAINED_FEW_MEMBERS", 
    "WILL_FULL_TRAINED_PERSONAL", 
    "tips"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "getSelectedTankman", 
    "selectedIdx", 
    "selectedTman", 
    "selectedTmanWithIssues", 
    "selectedTmanWithPerkLimit", 
    "validateTankman"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector.getSelectedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector.validateTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanId, idx, isMaxSkillXp, isUntrained, hasMaxSkillsEfficiency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_tankman", 
    "_tankmanCurrentVehicle", 
    "_tankmanID", 
    "_tankmanNativeVehicle", 
    "tankman", 
    "tankmanID", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.ContextBase"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext.tankmanID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.crewBooksViewedCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.quickEarnTmanSkills

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.context.sortItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

## Relationships

- gui.impl.lobby.crew.container_vews.quick_training.context - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setInitialPossibleValues (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setAquiringPersonalXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getMaxPossibleValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getLevelUpXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getSkillDownXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator._FreeXpStepperCalculator__convertToFreeXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator._countResultAndConvertToFreeXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getLevelDownXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setCurrentTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setManualInputPossibleValues (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getSkillUpXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.isSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.lvlCostXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.formattedSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.roundLvl (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.intSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter._cmp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.formatLvl (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.realSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.makeRealLvl (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.residualXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.hasPersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getBookCountById (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getAcquiringBooksXpValues (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getPersonalBookId (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.isBookPreSelecteed (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.books (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setFreeXpFromPreSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.preSelectedFreeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getAllAquiringBooksXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.hasCommonBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.freeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setPreSelectedBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.hasAnyBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.clearPreSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setPreSelectedFreeXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.TRAINING_TIPS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector.validateTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector.getSelectedTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **INHERITS** -> gui.impl.lobby.container_views.base.context.TankmanContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCurrentTankmanUseMorePersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isCurrTmanMaxTrained (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.getAcquiringFreeXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.vehicleID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updateBooks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.xpDefaultConversionRate (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__updateWithNewTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.crewBooks (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.selection (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCurrentTankmanUsePersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isFullCrew (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.crew (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.rewardBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.xpConversionDiscount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.maxPossibleXpCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCrewSelectPersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.xpDiscountConversionRate (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.stepper (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCrewLowTrainedTman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__setInitialCrewProperties (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.crewTip (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.accountMaxedTankmenCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCurrentTankmanUseFreeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.getPossibleCrewSkillsAndEfficiencies (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__getComputableFreeXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__getCrewBooks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.willAllTmenGainMaxXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.willAnyTmanBeMaxed (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updatePossibleCrewState (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updateOnGlobalSync (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isAllCrewMaxTrained (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCurrTmanMaxSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCrewSelectBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCrewMaxedTman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.slotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCrewUntrainedTman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updateOnFreeXpGlobalChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isMentoringLicenseEnabled (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.possibleMaxedTankmanName (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCrewSelectFreeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__getCurrentVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.postProgressionXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.alreadyMaxedTankmanName (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hiddenShopItems (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isSingleTankman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext - **INHERITS** -> gui.impl.lobby.container_views.base.context.ContextBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext.tankmanID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.CrewConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.CrewConstants - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.CrewConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)