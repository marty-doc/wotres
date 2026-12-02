# gui.Scaleform.daapi.view.lobby.ModuleInfoWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.ModuleInfoWindow
- **Objects:** 153
- **Updated:** 2026-12-02 11:01:02

## Objects

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/ModuleInfoWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CrewBookTooltipDataBlock", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "MENU", 
    "ModuleBlockTooltipData", 
    "ModuleInfoMeta", 
    "ModuleInfoWindow", 
    "ShellBlockToolTipData", 
    "View", 
    "_ms", 
    "absolute_import", 
    "contexts", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.CrewBookTooltipDataBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.CrewBookTooltipDataBlock._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.CrewBookTooltipDataBlock"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU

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

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getEffectsBlockConstructor", 
    "_getHeaderBlockConstructor", 
    "_getHighLightType", 
    "_getInventoryBlockConstructor", 
    "_getStatsBlockConstructor", 
    "_invalidateWidth", 
    "_packBlocks", 
    "itemsCache", 
    "itemsFactory"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._getEffectsBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._getHeaderBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._getHighLightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._getInventoryBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._getStatsBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._invalidateWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setModuleInfoS", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoMeta.as_setModuleInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoMeta.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_populate", 
    "_settingsCore", 
    "_updateModuleInfo", 
    "itemsCache", 
    "lobbyContext", 
    "onCancelClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow._updateModuleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ShellBlockToolTipData__getActiveShellMechanic", 
    "_ShellBlockToolTipData__getBasicIsUsedInCalculationsInfoBlock", 
    "_ShellBlockToolTipData__getExtraStatusBlock", 
    "_ShellBlockToolTipData__getStatsBlockConstructor", 
    "_invalidateWidth", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData._ShellBlockToolTipData__getActiveShellMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData._ShellBlockToolTipData__getBasicIsUsedInCalculationsInfoBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData._ShellBlockToolTipData__getExtraStatusBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData._ShellBlockToolTipData__getStatsBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellMechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData._invalidateWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.getSubContainersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.getUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundSpace)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.isViewModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.setCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.setParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.setUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.setupContextHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.viewScope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View"
}

### gui.Scaleform.daapi.view.lobby.ModuleInfoWindow._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.CrewBookTooltipDataBlock - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.CrewBookTooltipDataBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.CrewBookTooltipDataBlock._packBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow._updateModuleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow - **IMPORTS** -> gui.shared.tooltips.contexts (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData._packBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData._invalidateWidth (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData._ShellBlockToolTipData__getActiveShellMechanic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData._ShellBlockToolTipData__getExtraStatusBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData._ShellBlockToolTipData__getBasicIsUsedInCalculationsInfoBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ShellBlockToolTipData._ShellBlockToolTipData__getStatsBlockConstructor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._packBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._getHighLightType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._getEffectsBlockConstructor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._invalidateWidth (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._getHeaderBlockConstructor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._getStatsBlockConstructor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleBlockTooltipData._getInventoryBlockConstructor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoMeta.as_setModuleInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **INHERITS** -> gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.getUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.getParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.layer (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.setUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.setupContextHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.key (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.initSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.canBeClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.viewScope (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.isViewModal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.uniqueName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.soundManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.setParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.View.getSubContainersSettings (Runtime class dictionary)