# gui.impl.lobby.crew.dialogs.mentor_assignment_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.dialogs.mentor_assignment_dialog
- **Objects:** 106
- **Updated:** 2026-12-02 11:11:26

## Objects

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/dialogs/mentor_assignment_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BaseCrewDialogTemplateView", 
    "CancelButton", 
    "ConfirmButton", 
    "DialogButtons", 
    "DisplayFlags", 
    "EmptySkillTooltip", 
    "IAppLoader", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "MentorAssignmentDialog", 
    "MentorAssignmentDialogModel", 
    "NAMES", 
    "R", 
    "SOUNDS", 
    "SoundGroups", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipConstants", 
    "_packTankman", 
    "crewMemberRealSkillLevel", 
    "dependency", 
    "getTankmanIndex", 
    "packBaseTankman", 
    "setTmanMajorSkillsModel", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.BaseCrewDialogTemplateView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_closeClickHandler", 
    "_isClosed"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.BaseCrewDialogTemplateView._closeClickHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.BaseCrewDialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.CancelButton

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.ConfirmButton

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.DisplayFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLERESPONSIVECONTENTPOSITION", 
    "RESPONSIVECLOSEPOSITION", 
    "RESPONSIVEHEADER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.DisplayFlags._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.DisplayFlags"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_skillIndex", 
    "_tankman", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Battle Logic, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Battle Logic, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Turrets and Guns, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_MentorAssignmentDialog__getSkillLevel", 
    "_MentorAssignmentDialog__loseXp", 
    "_MentorAssignmentDialog__onInputChange", 
    "_MentorAssignmentDialog__sourceTankman", 
    "_MentorAssignmentDialog__targetTankman", 
    "_MentorAssignmentDialog__targetVehicle", 
    "_MentorAssignmentDialog__totalXp", 
    "_MentorAssignmentDialog__updateSubmitButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_finalize", 
    "_getEvents", 
    "_itemsCache", 
    "_itemsFactory", 
    "_onLoaded", 
    "_onLoading", 
    "_toolTipMgr", 
    "_updateData", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._MentorAssignmentDialog__getSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDonor, skillName, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._MentorAssignmentDialog__onInputChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Controls and Input

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._MentorAssignmentDialog__updateSubmitButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_initialize", 
    "getIsConfirmRequire", 
    "getIsSourceMaxXp", 
    "getIsTargetMaxXp", 
    "getNation", 
    "getSourceTankmanType", 
    "getTargetTankmanType", 
    "getXpLose", 
    "getXpTransfer", 
    "onInputChange", 
    "setIsConfirmRequire", 
    "setIsSourceMaxXp", 
    "setIsTargetMaxXp", 
    "setNation", 
    "setXpLose", 
    "setXpTransfer", 
    "sourceTankman", 
    "targetTankman"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getIsConfirmRequire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getIsSourceMaxXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getIsTargetMaxXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getSourceTankmanType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getTargetTankmanType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getXpLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getXpTransfer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setIsConfirmRequire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setIsSourceMaxXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setIsTargetMaxXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setXpLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setXpTransfer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.sourceTankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.targetTankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.SOUNDS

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

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TooltipConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "COMMANDER_BONUS", 
    "CREW_SKILL_UNTRAINED", 
    "DIRECTIVE", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_FULLY_TRAINED", 
    "SKILL", 
    "SKILLS_EFFICIENCY", 
    "SKILL_ALT", 
    "SKIN", 
    "TANKMAN", 
    "TANKMAN_NOT_RECRUITED", 
    "UNIQUE_VOICEOVER_WITCHES", 
    "VEHICLE_CREW_MEMBER_IN_HANGAR", 
    "VEHICLE_PREVIEW_CREW_MEMBER", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TooltipConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TooltipConstants"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog._packTankman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vmTankman, guiTankman)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.crewMemberRealSkillLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.getTankmanIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, slotIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.packBaseTankman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vmTankman, tankman)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.setTmanMajorSkillsModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.ConfirmButton - **INHERITS** -> gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.DisplayFlags - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.DisplayFlags - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.DisplayFlags._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **INHERITS** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._MentorAssignmentDialog__getSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._MentorAssignmentDialog__onInputChange (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._MentorAssignmentDialog__updateSubmitButton (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._updateData (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.BaseCrewDialogTemplateView - **INHERITS** -> gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.BaseCrewDialogTemplateView - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.BaseCrewDialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **INHERITS** -> gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setXpLose (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.sourceTankman (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getIsTargetMaxXp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getXpLose (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getIsConfirmRequire (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setIsConfirmRequire (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setIsTargetMaxXp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setIsSourceMaxXp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.targetTankman (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setXpTransfer (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getTargetTankmanType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getIsSourceMaxXp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getXpTransfer (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getSourceTankmanType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TooltipConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TooltipConstants - **DECLARES_METHOD** -> gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.CancelButton - **INHERITS** -> gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)