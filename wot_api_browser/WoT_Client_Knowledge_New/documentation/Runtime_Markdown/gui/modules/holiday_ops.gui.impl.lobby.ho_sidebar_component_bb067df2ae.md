# holiday_ops.gui.impl.lobby.ho_sidebar_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.ho_sidebar_component
- **Objects:** 284
- **Updated:** 2026-12-02 11:19:21

## Objects

### holiday_ops.gui.impl.lobby.ho_sidebar_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "BaseStateObserver", 
    "CHALLENGE_TAB_TO_CAMERA_OBJ", 
    "ChallengeTabsController", 
    "Collections", 
    "CustomizationObjects", 
    "Event", 
    "FriendGladeTabsController", 
    "GUI_ITEM_TYPE", 
    "GladeTabsController", 
    "HOObjects", 
    "HOSidebar", 
    "HOWidgetTopMenu", 
    "HoSidebarModel", 
    "HolidayOps", 
    "HolidayOpsSoundConfigKeys", 
    "HolidayOpsSoundEvents", 
    "HolidayOpsSoundStates", 
    "HolidayOpsSoundsManager", 
    "HolidayOpsState", 
    "ICelebrityController", 
    "ICelebritySceneController", 
    "IFriendServiceController", 
    "IHolidayOpsController", 
    "IHolidayOpsTriggerHintsController", 
    "ISettingsCore", 
    "IWalletController", 
    "MarketplaceTabsController", 
    "SimpleNotifier", 
    "SyncDataKeys", 
    "ViewComponent", 
    "ViewWithSidebarStateObserver", 
    "_GLADE_SOUNDS_MAP", 
    "_GUESTS_SOUNDS_MAP", 
    "_MARKETPLACE_SOUNDS_MAP", 
    "_SidebarStatesObserver", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "getCollectingCooldownTime", 
    "getLastPathSegment", 
    "getLobbyStateMachine", 
    "getMainMenuName", 
    "typing", 
    "uniprof", 
    "viewitems", 
    "visitor"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ChallengeTabsController__hoController", 
    "_ChallengeTabsController__triggerHintsController", 
    "_updateCelebrityA", 
    "_updateSackOwner", 
    "_updateStaff", 
    "_updateTournament", 
    "getSettingKeysForUpdate", 
    "tabOrderKey"
  ], 
  "bases": [
    "holiday_ops.gui.impl.tabs_controller.HOTabsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateCelebrityA

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateSackOwner

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateStaff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateTournament

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController"
}

**Additional Topics:** Entities and Components, Clans and Team Play, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController.getSettingKeysForUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.Collections

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "NewYear18", 
    "NewYear19", 
    "NewYear20", 
    "NewYear21", 
    "NewYear22", 
    "NewYear23", 
    "NewYear24", 
    "NewYear25", 
    "NewYear26", 
    "Previous"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.CustomizationObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "FAIR", 
    "FIR", 
    "INSTALLATION", 
    "WITH_RANDOM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_FriendGladeTabsController__friendsService", 
    "_FriendGladeTabsController__hoController", 
    "_updateFair", 
    "_updateFir", 
    "_updateInstallation", 
    "_updateResources", 
    "_updateTown", 
    "clearData", 
    "tabOrderKey"
  ], 
  "bases": [
    "holiday_ops.gui.impl.tabs_controller.HOTabsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateFair

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateFir

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateInstallation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateTown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController.clearData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GUI_ITEM_TYPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_GladeTabsController__hoController", 
    "_GladeTabsController__triggerHintsController", 
    "_updateFair", 
    "_updateFir", 
    "_updateInstallation", 
    "_updateResources", 
    "_updateTown", 
    "tabOrderKey"
  ], 
  "bases": [
    "holiday_ops.gui.impl.tabs_controller.HOTabsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateFair

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateFir

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateInstallation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateTown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_HOSidebar__celebrityController", 
    "_HOSidebar__celebritySceneController", 
    "_HOSidebar__checkCooldown", 
    "_HOSidebar__clearTabs", 
    "_HOSidebar__fillTabs", 
    "_HOSidebar__friendsService", 
    "_HOSidebar__getEntranceSoundEvent", 
    "_HOSidebar__getExitSoundEvent", 
    "_HOSidebar__getSoundEvent", 
    "_HOSidebar__getSoundStateGroup", 
    "_HOSidebar__getSoundStateValue", 
    "_HOSidebar__hoController", 
    "_HOSidebar__onCelebCompletedTokensUpdated", 
    "_HOSidebar__onChangeTab", 
    "_HOSidebar__onDataUpdated", 
    "_HOSidebar__onExitTab", 
    "_HOSidebar__onFriendsUpdated", 
    "_HOSidebar__onInventoryUpdate", 
    "_HOSidebar__onQuestUpdated", 
    "_HOSidebar__onResourcesUpdated", 
    "_HOSidebar__onSacksUpdated", 
    "_HOSidebar__onSettingsChanged", 
    "_HOSidebar__onSwitchView", 
    "_HOSidebar__onTriggerHintsStateChanged", 
    "_HOSidebar__onWalletStatusChanged", 
    "_HOSidebar__selectTab", 
    "_HOSidebar__settingsCore", 
    "_HOSidebar__triggerHintsController", 
    "_HOSidebar__updateTabs", 
    "_HOSidebar__validateTabs", 
    "_HOSidebar__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__checkCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__clearTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__fillTabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getEntranceSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getExitSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getSoundStateGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getSoundStateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onCelebCompletedTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onChangeTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keys, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onExitTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onFriendsUpdated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onQuestUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onResourcesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onSacksUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onSwitchView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onTriggerHintsStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onWalletStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__selectTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__updateTabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__validateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Security and Validation

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOWidgetTopMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "VIEW_NAME_CHALLENGE", 
    "VIEW_NAME_FRIEND_GLADE", 
    "VIEW_NAME_GLADE", 
    "VIEW_NAME_MARKETPLACE", 
    "_initialize", 
    "getTriggerHintTabsType", 
    "triggerHintTabs"
  ], 
  "bases": [
    "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.ho_sidebar_common_model.HoSidebarCommonModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel.getTriggerHintTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel.triggerHintTabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundConfigKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ENTRANCE_EVENT", 
    "EXIT_EVENT", 
    "STATE_GROUP", 
    "STATE_VALUE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ADD_COLOR_FIR", 
    "ADD_TOY_BIG_GARLANDS", 
    "ADD_TOY_KITCHEN_ATTRACTION", 
    "ADD_TOY_KITCHEN_BBQ", 
    "ADD_TOY_KITCHEN_TABLE", 
    "ADD_TOY_SNOWTANK", 
    "ADD_TOY_SNOWTANK_LIGHT", 
    "ADD_TOY_TREE", 
    "ADD_TOY_TREE_DOWN", 
    "ALBUM_SELECT_2018", 
    "ALBUM_SELECT_2018_EXIT", 
    "ALBUM_SELECT_2019", 
    "ALBUM_SELECT_2019_EXIT", 
    "ALBUM_SELECT_2020", 
    "ALBUM_SELECT_2020_EXIT", 
    "ALBUM_SELECT_2021", 
    "ALBUM_SELECT_2021_EXIT", 
    "ALBUM_SELECT_2022", 
    "ALBUM_SELECT_2022_EXIT", 
    "ALBUM_SELECT_2023", 
    "ALBUM_SELECT_2023_EXIT", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_A_EXIT", 
    "CELEBRITY_CAT", 
    "CELEBRITY_CAT_EXIT", 
    "CELEBRITY_EXIT", 
    "CELEBRITY_HQ", 
    "CELEBRITY_HQ_EXIT", 
    "CELEBRITY_SCREEN_REWARD", 
    "CELEBRITY_SCREEN_REWARD_EXIT", 
    "CHALLENGE", 
    "CHALLENGE_EXIT", 
    "CHANGE_CITY_NAME", 
    "CITY_NAME_SELECTING_ENTER", 
    "ENTER_CUSTOM", 
    "FAIR", 
    "FAIR_EXIT", 
    "FRIENDS", 
    "FRIENDS_EXIT", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "GIFT_MACHINE_DEFAULT_TRANSITION", 
    "GIFT_MACHINE_SWITCH", 
    "GLADE", 
    "GLADE_EXIT", 
    "MARKETPLACE", 
    "MARKETPLACE_EXIT", 
    "REMOVE_COLOR_FIR", 
    "REMOVE_SACK_OWNER_EFFECT", 
    "REMOVE_TOY_EFFECT_CIRCLE", 
    "REMOVE_TOY_EFFECT_EXPL", 
    "REMOVE_TOY_EFFECT_SMALL", 
    "RESOURCES", 
    "RESOURCES_EXIT", 
    "REWARDS_LEVELS", 
    "REWARDS_LEVELS_EXIT", 
    "SACK_OWNER", 
    "SACK_OWNER_EXIT", 
    "SIDE_BAR_CLICK", 
    "SNOWTANK", 
    "SNOWTANK_EXIT", 
    "TAB_BAR_CLICK", 
    "TOYS", 
    "TOYS_EXIT", 
    "TRANSITION_CELEBRITY", 
    "TRANSITION_FAIR", 
    "TRANSITION_INSTALLATION", 
    "TRANSITION_RESOURCES", 
    "TRANSITION_TREE", 
    "TREE", 
    "TREE_EXIT", 
    "TUTORIAL_START", 
    "UNDER_SPACE", 
    "UNDER_SPACE_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_HQ", 
    "CHALLENGE", 
    "FAIR", 
    "FRIENDS", 
    "FRIEND_HANGAR", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "HANGAR", 
    "HANGAR_VENDOR", 
    "HANGAR_VENDOR_ANIM", 
    "HANGAR_VENDOR_ANIM_OFF", 
    "HANGAR_VENDOR_ANIM_ON", 
    "HANGAR_VENDOR_MAIN", 
    "HANGAR_VENDOR_SHOP", 
    "MARKETPLACE", 
    "RESOURCES", 
    "REWARDS_LEVELS", 
    "SACK_OWNER", 
    "SNOWTANK", 
    "STATE_CELEBRITY", 
    "STATE_OVERLAY_HANGAR_GENERAL", 
    "STATE_OVERLAY_HANGAR_GENERAL_OFF", 
    "STATE_OVERLAY_HANGAR_GENERAL_ON", 
    "TOYS", 
    "TREE", 
    "UNDER_SPACE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_HolidayOpsSoundsManager__getCustomStateGroup", 
    "_HolidayOpsSoundsManager__getValueByKey", 
    "_HolidayOpsSoundsManager__playEvent", 
    "_hoController", 
    "clear", 
    "onEnterView", 
    "onExitView", 
    "playEvent", 
    "setEnterViewState", 
    "setFriendHangarState", 
    "setGiftMachineAnimState", 
    "setGiftMachineState", 
    "setHangarFilteredState", 
    "setHangarPlaceFriends", 
    "setOverlayState", 
    "setRTPC", 
    "setState", 
    "setSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.onEnterView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.onExitView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setEnterViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setFriendHangarState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setGiftMachineAnimState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setGiftMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isShop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setHangarFilteredState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setHangarPlaceFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setOverlayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, group, switch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HolidayOpsState__DEFAULT_CAMERAS", 
    "_HolidayOpsState__friendsService", 
    "_HolidayOpsState__handleSelectedEntityUpdated", 
    "_HolidayOpsState__hangarSpace", 
    "_HolidayOpsState__hoController", 
    "_HolidayOpsState__restoreObjectCamera", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getView", 
    "_onEntered", 
    "_onExited", 
    "_switchCameraToTank", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin", 
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._HolidayOpsState__restoreObjectCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._switchCameraToTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "doActionByCelebActionToken", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onCelebActionTokenUpdated", 
    "onCelebCompletedTokensUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.doActionByCelebActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.getAllReceivedTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.getAllTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.getCompletedGuestQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.isGuestQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.isGuestQuestsCompletedFully

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.completedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.completedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.fullyCompletedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.fullyCompletedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.hasNewCompletedQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.isChallengeCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.isInChallengeView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.marathonQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.onEnterChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.onExitChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.quests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.questsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Animation, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Animation, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "checkForGuestARequirements", 
    "checkForMarketplaceRequirements", 
    "checkForTournamentRequirements", 
    "getActiveMenuTabs", 
    "hide", 
    "onStateChanged", 
    "setActiveSidebarTabs", 
    "triggerHintsState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.checkForGuestARequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.checkForTournamentRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Clans and Team Play, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.getActiveMenuTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.setActiveSidebarTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, menuName, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.triggerHintsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_updateCategory1", 
    "_updateCategory2", 
    "_updateCategory3", 
    "_updateCategory4", 
    "_updateCategory5", 
    "_updatePreviousCategory", 
    "tabOrderKey"
  ], 
  "bases": [
    "holiday_ops.gui.impl.tabs_controller.HOTabsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory1

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory2

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory3

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory4

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory5

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updatePreviousCategory

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.SimpleNotifier"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_sidebar_component.SyncDataKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_sidebar_component.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.getCollectingCooldownTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.getLastPathSegment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages

### holiday_ops.gui.impl.lobby.ho_sidebar_component.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.getMainMenuName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_sidebar_component.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__checkCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onSwitchView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__clearTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onExitTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onQuestUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getSoundStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__selectTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__updateTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onSacksUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onFriendsUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__fillTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onResourcesUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getExitSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onWalletStatusChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onTriggerHintsStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onChangeTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onCelebCompletedTokensUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getSoundStateValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__validateTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onInventoryUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getEntranceSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.onStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.Collections - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.SyncDataKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController - **INHERITS** -> holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateFair (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController.clearData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateInstallation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateFir (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateTown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOObjects - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._HolidayOpsState__restoreObjectCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._switchCameraToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOWidgetTopMenu - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController - **INHERITS** -> holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateFair (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateInstallation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateFir (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateTown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.status (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.componentsStatuses (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.isNotAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.isSyncing (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController - **INHERITS** -> holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory4 (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory5 (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory1 (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory2 (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory3 (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updatePreviousCategory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.SimpleNotifier - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel - **INHERITS** -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.ho_sidebar_common_model.HoSidebarCommonModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel.getTriggerHintTabsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel.triggerHintTabs (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_sidebar_component - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController - **INHERITS** -> holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController.getSettingKeysForUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateSackOwner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateCelebrityA (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateStaff (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateTournament (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.CustomizationObjects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundConfigKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component - **IMPORTS** -> Event (Runtime module namespace reference)