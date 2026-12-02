# gui.battle_control.controllers.prebattle_setups_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.prebattle_setups_ctrl
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:12

## Objects

### gui.battle_control.controllers.prebattle_setups_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BattleCooldownManager", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "EXT_DATA_MODIFIERS_KEY", 
    "EXT_DATA_PROGRESSION_KEY", 
    "EXT_DATA_SLOT_KEY", 
    "GAME", 
    "IBattleSessionProvider", 
    "IGuiItemsFactory", 
    "IPrebattleSetupsController", 
    "IPrebattleSetupsListener", 
    "ISettingsCore", 
    "MethodsRules", 
    "PrebattleSetupsController", 
    "Sounds", 
    "TANK_SETUP_GROUPS", 
    "TankSetupLayouts", 
    "TankSetups", 
    "VEHICLE_SIEGE_STATE", 
    "Vehicle", 
    "VehicleState", 
    "_EXT_ENHANCEMENTS_KEY", 
    "_EXT_PROGRESSION_MODS", 
    "_EXT_RESPAWN_BOOST", 
    "_EXT_SIEGE_STATE_KEY", 
    "_SETUP_NAME_TO_LAYOUT", 
    "_SWITCH_SETUPS_ACTION", 
    "_States", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getActiveModifications", 
    "getCircularVisionRadius", 
    "getFirstReloadTime", 
    "getInstalledShells", 
    "getVehicleFactors", 
    "logging", 
    "playSound", 
    "setDisabledSwitches", 
    "setFeatures", 
    "typing", 
    "unpackActionCDs", 
    "updateInvInstalled", 
    "vehicles", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_showSysMessage", 
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager._showSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.EXT_DATA_PROGRESSION_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehPostProgression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setups_ctrl.EXT_DATA_SLOT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customRoleSlotTypeId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Turrets and Guns

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "hideSetupsView", 
    "onArenaLoaded", 
    "showSetupsView", 
    "stopSetupsSelection", 
    "updateVehicleParams", 
    "updateVehicleSetups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.hideSetupsView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.onArenaLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.showSetupsView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.stopSetupsSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.updateVehicleParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, factors)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.updateVehicleSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.delay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName, notification, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.delayable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.isDelayerProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.isSkipable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.processDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.skip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.skipListenerNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 60, 
  "attribute_names": [
    "_PrebattleSetupsController__arenaLoaded", 
    "_PrebattleSetupsController__cooldown", 
    "_PrebattleSetupsController__extData", 
    "_PrebattleSetupsController__hasValidCaps", 
    "_PrebattleSetupsController__invData", 
    "_PrebattleSetupsController__isSelectionAvailable", 
    "_PrebattleSetupsController__isSelectionShouldEnded", 
    "_PrebattleSetupsController__isSelectionShouldStarted", 
    "_PrebattleSetupsController__isSelectionStopped", 
    "_PrebattleSetupsController__itemsFactory", 
    "_PrebattleSetupsController__onFiniStepCompleted", 
    "_PrebattleSetupsController__onInitStepCompleted", 
    "_PrebattleSetupsController__onStartSelection", 
    "_PrebattleSetupsController__playerVehicleID", 
    "_PrebattleSetupsController__postProgressionState", 
    "_PrebattleSetupsController__sessionProvider", 
    "_PrebattleSetupsController__settingsCore", 
    "_PrebattleSetupsController__state", 
    "_PrebattleSetupsController__updateAmmoCtrl", 
    "_PrebattleSetupsController__updateAmmoCtrlParams", 
    "_PrebattleSetupsController__updateFeedbackParams", 
    "_PrebattleSetupsController__updateGuiVehicle", 
    "_PrebattleSetupsController__updatePeriod", 
    "_PrebattleSetupsController__updateSetupIndexes", 
    "_PrebattleSetupsController__updateSiegeState", 
    "_PrebattleSetupsController__updateState", 
    "_PrebattleSetupsController__vehicle", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "getPrebattleSetupsVehicle", 
    "getPrebattleVehicleID", 
    "getSlotItem", 
    "invalidatePeriodInfo", 
    "isArenaLoaded", 
    "isSelectionEnded", 
    "isSelectionStarted", 
    "onCurrentShellUpdate", 
    "setCrew", 
    "setDisabledSwitches", 
    "setDynSlotType", 
    "setEnhancements", 
    "setInvData", 
    "setPeriodInfo", 
    "setPlayerVehicle", 
    "setPostProgression", 
    "setRespawnReloadFactor", 
    "setSetups", 
    "setSetupsIndexes", 
    "setSiegeState", 
    "setVehicleAttrs", 
    "setViewComponents", 
    "startControl", 
    "stopControl", 
    "stopSelection", 
    "switchLayout", 
    "updateLayoutIndexes"
  ], 
  "bases": [
    "gui.shared.utils.MethodsRules.MethodsRules", 
    "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionShouldEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionShouldStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__onFiniStepCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__onInitStepCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__onStartSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__postProgressionState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateAmmoCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateAmmoCtrlParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateFeedbackParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateGuiVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updatePeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateSetupIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateSiegeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getPrebattleSetupsVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getPrebattleVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, layout, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.isArenaLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.isSelectionEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.isSelectionStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.onCurrentShellUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setDisabledSwitches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setDynSlotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setEnhancements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setInvData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setRespawnReloadFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setSetupsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setSiegeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setVehicleAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.stopSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.switchLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.updateLayoutIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setupsIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.TankSetupLayouts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.TankSetups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Turrets and Guns

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Turrets and Guns

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Turrets and Guns

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Turrets and Guns

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultFeaturesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultPairsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultUnlocksState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.addDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.addFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.addUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.clean

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.disabledSwitches

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.features

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.getPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.hasFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isResearchedTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.pairs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removeDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removeFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removePair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removeUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.setPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID, pairTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toActionCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toBattleActionCDsPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toggleSwitchLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setups_ctrl._EXT_ENHANCEMENTS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

extEnhancements

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl._EXT_PROGRESSION_MODS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

extActiveProgression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setups_ctrl._EXT_RESPAWN_BOOST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

respawnReloadTimeFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl._SWITCH_SETUPS_ACTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl._States

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CREW", 
    "DISABLED_SWITCHES", 
    "DYN_SLOT", 
    "ENHANCEMENTS", 
    "IDLE", 
    "INIT_COMPLETE", 
    "INIT_READY", 
    "PROGRESSION", 
    "RESPAWN", 
    "SELECTION_AWAIT_HIDING", 
    "SELECTION_ENDED", 
    "SELECTION_STARTED", 
    "SELECTION_STOPPED", 
    "SETUPS", 
    "SETUPS_INDEXES", 
    "VEHICLE_ID"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.prebattle_setups_ctrl.getFirstReloadTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.getInstalledShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellsCDs, shellsLayout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.setDisabledSwitches

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state, groupIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.updateInvInstalled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (invData, setupsIndexes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setups_ctrl.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **INHERITS** -> gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setDisabledSwitches (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setEnhancements (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.switchLayout (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setInvData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateSetupIndexes (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__postProgressionState (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateAmmoCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.stopSelection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.isSelectionStarted (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setRespawnReloadFactor (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionAvailable (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateGuiVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionShouldStarted (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updatePeriod (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setPostProgression (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setVehicleAttrs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getSlotItem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateFeedbackParams (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setDynSlotType (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__onStartSelection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__onFiniStepCompleted (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateSiegeState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionStopped (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.isSelectionEnded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.isArenaLoaded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getPrebattleSetupsVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateAmmoCtrlParams (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getPrebattleVehicleID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionShouldEnded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.updateLayoutIndexes (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setSetupsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setSiegeState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setSetups (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.onCurrentShellUpdate (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__onInitStepCompleted (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager._showSysMessage (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager.lookupName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.updateVehicleParams (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.updateVehicleSetups (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.showSetupsView (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.hideSetupsView (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.onArenaLoaded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.stopSetupsSelection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.TankSetups - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.delayable (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.delay (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.isSkipable (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.skip (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.processDelayer (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.features (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.addFeature (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.getDefaultState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removePair (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toActionCDs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removeUnlock (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isEmpty (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.hasFeature (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.setPair (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isUnlocked (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toRawData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.addUnlock (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.unlocks (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.getPair (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.pairs (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removeFeature (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.clean (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_setups_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl._States - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.TankSetupLayouts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeDescr (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasTurrets (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.roleLabel (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.radio (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.lastCrew (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._getShortInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isGroupReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isLocked (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.roleActions (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.consumables (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.settings (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.gun (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.initCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAnchors (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.clanLock (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.optDevices (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.postProgression (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tags (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._buildCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.searchableUserName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSelected (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayRent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.miscAttrs (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setOutfits (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEvent (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPurchased (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.chassis (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.bonuses (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._compare (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.buyPrices (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canSell (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isWotPlus (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.turret (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInBattle (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.lock (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCollectible (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.type (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.engine (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInUnit (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconContour (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.battleBoosters (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.repairCost (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setupLayouts (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getMechanics (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.discountPercentage (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasConsumables (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isScout (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.restorePrice (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.longUserName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isXPToTman (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setCustomState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasStyle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeUserName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.clearCustomState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayPurchase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasOutfit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFavorite (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconSmall (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasLockMode (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isObserver (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.unlockedBy (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canTradeIn (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isExternalRent (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isBroken (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.crew (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRented (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSecret (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentCompensation (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.name (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.level (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canTradeOff (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getRentPackage (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPremium (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.groupIDs (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTelecom (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isUnique (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.health (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.invID (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRentable (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasShells (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._getDescriptor (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFullyElite (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.modules (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.outfits (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconUnique (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.minRentDuration (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getShopIcon (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.xp (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.shells (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isDisabled (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayRestore (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewFull (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._mayPurchase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAlive (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.compactDescr (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.battleAbilities (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isElite (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSpecial (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.fuelTank (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.fullDescription (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentPackages (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.copyCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.crewIndices (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._sortByType (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasCrew (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCustomState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.modelState (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.role (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isModeHidden (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.minRentPrice (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.icon (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.userName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getOutfit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.installPostProgression (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.shortUserName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Sounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setups_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setups_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setDisabledSwitches (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setEnhancements (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.switchLayout (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.isArenaLoaded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setDynSlotType (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setSetups (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.getPrebattleSetupsVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setVehicleAttrs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.getPrebattleVehicleID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.getSlotItem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.isSelectionStarted (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setRespawnReloadFactor (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setPostProgression (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.stopSelection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setSetupsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setSiegeState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.onCurrentShellUpdate (Runtime class dictionary)