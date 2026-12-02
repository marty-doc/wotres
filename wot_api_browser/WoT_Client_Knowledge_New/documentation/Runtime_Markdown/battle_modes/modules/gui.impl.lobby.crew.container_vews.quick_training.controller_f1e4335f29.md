# gui.impl.lobby.crew.container_vews.quick_training.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.quick_training.controller
- **Objects:** 83
- **Updated:** 2026-12-02 11:11:21

## Objects

### gui.impl.lobby.crew.container_vews.quick_training.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BigWorld", 
    "CREW_BOOKS_PURCHASE_ENABLED", 
    "FREE_XP_STEPPER_ACTION", 
    "GUI_ITEM_TYPE", 
    "HelpNavigateFrom", 
    "ILobbyContext", 
    "IS_MENTORING_LICENSE_ENABLED", 
    "InteractionController", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "QuickTrainingInteractionController", 
    "QuickTrainingViewEvents", 
    "SOUNDS", 
    "SoundGroups", 
    "_ACTION_KEY", 
    "_ACTION_TYPE_KEY", 
    "_ADD_KEY", 
    "_PERCENT_KEY", 
    "dependency", 
    "dialogs", 
    "event_dispatcher", 
    "factory", 
    "goodie_constants", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.CREW_BOOKS_PURCHASE_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isCrewBooksPurchaseEnabled

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.GUI_ITEM_TYPE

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

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.HelpNavigateFrom

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "PERSONALDATA", 
    "PERSONALFILE", 
    "QUICKTRAINING", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.HelpNavigateFrom._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.HelpNavigateFrom"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext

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

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.IS_MENTORING_LICENSE_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isMentoringLicenseEnabled

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "context", 
    "eventsProvider", 
    "itemsCache", 
    "refresh", 
    "subscribe", 
    "unsubscribe", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.eventsProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.view

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.controller.NO_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.NO_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_QuickTrainingInteractionController__clearAllSelection", 
    "_QuickTrainingInteractionController__refreshStepperWithAcquiringXp", 
    "_QuickTrainingInteractionController__updatePossibleCrewXp", 
    "_getEvents", 
    "_getEventsProvider", 
    "_onBookMouseEnter", 
    "_onBookSelected", 
    "_onBuyBook", 
    "_onCancel", 
    "_onFreeXpManualInput", 
    "_onFreeXpMouseEnter", 
    "_onFreeXpSelected", 
    "_onFreeXpStepperUpdate", 
    "_onLearn", 
    "_onMentoringClick", 
    "_onPostProgression", 
    "_onServerSettingsChange", 
    "lobbyContext", 
    "onAbout", 
    "onCardMouseLeave", 
    "onChangeTankman", 
    "onEmptyWidgetSlotClick", 
    "onGlobalFreeXpChange", 
    "onGoodiesUpdate", 
    "onInventoryUpdate"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.controllers.InteractionController"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._QuickTrainingInteractionController__clearAllSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._QuickTrainingInteractionController__refreshStepperWithAcquiringXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._QuickTrainingInteractionController__updatePossibleCrewXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onBookMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bookId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onBookSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bookId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onBuyBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bookId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpManualInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpStepperUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onMentoringClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onAbout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onCardMouseLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onEmptyWidgetSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onGlobalFreeXpChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onGoodiesUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingViewEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.container_views.base.events.ComponentEventsBase"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.controller.SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "CONVERSION_AWARD", 
    "CREW_BOOKS_ENTRANCE", 
    "CREW_CHANGE_ROLE", 
    "CREW_LEARN_CLICK", 
    "CREW_PERK_UPGRADE", 
    "CREW_RESET_PERK_HUGE_LOSS", 
    "CREW_RESET_PERK_NO_LOSS", 
    "CREW_RESET_PERK_SELECTION", 
    "CREW_RESET_PERK_XP_LOSS", 
    "CREW_TANK_CLICK", 
    "CREW_TIPS_ERROR", 
    "CREW_TIPS_NOTIFICATION", 
    "MENTORING_LICENSE_AWARD", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "OVERLAY_SOUND_SPACE", 
    "STATE_PLACE", 
    "STATE_PLACE_BARRAKS", 
    "STATE_PLACE_HANGAR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.controller._ACTION_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

action

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller._ACTION_TYPE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

actionType

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller._ADD_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

add

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.controller._PERCENT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

percent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.eventsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.view (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.controller - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller - **IMPORTS** -> goodies.goodie_constants (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller.HelpNavigateFrom - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller.HelpNavigateFrom - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.HelpNavigateFrom._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **INHERITS** -> gui.impl.lobby.container_views.base.controllers.InteractionController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpStepperUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onGlobalFreeXpChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onBookMouseEnter (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onBuyBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onBookSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onCancel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._QuickTrainingInteractionController__clearAllSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onCardMouseLeave (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpManualInput (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpMouseEnter (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onLearn (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._QuickTrainingInteractionController__refreshStepperWithAcquiringXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._QuickTrainingInteractionController__updatePossibleCrewXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onAbout (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onEmptyWidgetSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onMentoringClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onGoodiesUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingViewEvents - **INHERITS** -> gui.impl.lobby.container_views.base.events.ComponentEventsBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)