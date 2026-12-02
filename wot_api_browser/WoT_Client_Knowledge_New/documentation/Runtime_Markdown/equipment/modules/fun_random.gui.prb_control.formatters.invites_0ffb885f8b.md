# fun_random.gui.prb_control.formatters.invites

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.prb_control.formatters.invites
- **Objects:** 98
- **Updated:** 2026-12-02 10:59:52

## Objects

### fun_random.gui.prb_control.formatters.invites

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/prb_control/formatters/invites.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunPrbInviteHtmlTextFormatter", 
    "FunSubModesWatcher", 
    "IItemsCache", 
    "PrbInviteHtmlTextFormatter", 
    "R", 
    "REQ_CRITERIA", 
    "UNKNOWN_EVENT_ID", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "hasSpecifiedSubMode", 
    "makeTooltip"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunPrbInviteHtmlTextFormatter__getDetailedModeName", 
    "_FunPrbInviteHtmlTextFormatter__hasAnyVehicle", 
    "_FunPrbInviteHtmlTextFormatter__itemsCache", 
    "_getTitle", 
    "canAcceptInvite", 
    "getIconPath", 
    "updateTooltips"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter._FunPrbInviteHtmlTextFormatter__getDetailedModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter._FunPrbInviteHtmlTextFormatter__hasAnyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication, Vehicles

### fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter._getTitle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter.getIconPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter"
}

**Additional Topics:** File System and Packages, User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter.updateTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite, canAccept, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.IItemsCache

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

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.formatters.invites.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### fun_random.gui.prb_control.formatters.invites.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.formatters.invites.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.formatters.invites.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_getTitle", 
    "canAcceptInvite", 
    "getComment", 
    "getIconName", 
    "getIconPath", 
    "getNote", 
    "getState", 
    "getText", 
    "getTitle", 
    "getWarning", 
    "prbDispatcher", 
    "prbInvites", 
    "updateTooltips"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.InviteFormatter"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getIconPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** File System and Packages, User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.prbInvites

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.updateTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite, canAccept, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA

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

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### fun_random.gui.prb_control.formatters.invites.UNKNOWN_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.hasSpecifiedSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### fun_random.gui.prb_control.formatters.invites.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter - **INHERITS** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter (Runtime class __bases__)
- fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter._FunPrbInviteHtmlTextFormatter__hasAnyVehicle (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter.getIconPath (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter.canAcceptInvite (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter.updateTooltips (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter._getTitle (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunPrbInviteHtmlTextFormatter._FunPrbInviteHtmlTextFormatter__getDetailedModeName (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **INHERITS** -> gui.prb_control.formatters.invites.InviteFormatter (Runtime class __bases__)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getIconPath (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getState (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getIconName (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.prbInvites (Runtime property descriptor)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.canAcceptInvite (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getNote (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.updateTooltips (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getText (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter._getTitle (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.prbDispatcher (Runtime property descriptor)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getTitle (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getComment (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getWarning (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.NONE (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.SHELL (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.SECRET (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.BADGE (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.ALL (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.prb_control.formatters.invites.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.formatters.invites.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.prb_control.formatters.invites.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.formatters.invites.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.prb_control.formatters.invites.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.formatters.invites.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.prb_control.formatters.invites.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.prb_control.formatters.invites.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.prb_control.formatters.invites.IItemsCache.onDisconnected (Runtime class dictionary)