# TeamInfoComp7Component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/TeamInfoComp7Component
- **Objects:** 79
- **Updated:** 2026-12-02 10:57:07

## Objects

### TeamInfoComp7Component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/TeamInfoComp7Component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "CallbackDelayer", 
    "Comp7CoreKeys", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "REQUEST_COOLDOWN", 
    "TeamInfoComp7Component", 
    "VOIP", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### TeamInfoComp7Component.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### TeamInfoComp7Component.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### TeamInfoComp7Component.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### TeamInfoComp7Component.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### TeamInfoComp7Component.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### TeamInfoComp7Component.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### TeamInfoComp7Component.Comp7CoreKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ROLE_SKILL_LEVEL", 
    "VOIP_CONNECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.Comp7CoreKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.Comp7CoreKeys"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### TeamInfoComp7Component.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider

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

### TeamInfoComp7Component.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### TeamInfoComp7Component.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### TeamInfoComp7Component.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### TeamInfoComp7Component.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### TeamInfoComp7Component.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### TeamInfoComp7Component.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### TeamInfoComp7Component.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### TeamInfoComp7Component.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### TeamInfoComp7Component.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### TeamInfoComp7Component.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### TeamInfoComp7Component.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### TeamInfoComp7Component.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### TeamInfoComp7Component.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### TeamInfoComp7Component.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### TeamInfoComp7Component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### TeamInfoComp7Component.REQUEST_COOLDOWN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 86, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### TeamInfoComp7Component.TeamInfoComp7Component

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_TeamInfoComp7Component__getVehicleBanCtrl", 
    "_TeamInfoComp7Component__invalidateRoleSkillLevels", 
    "_TeamInfoComp7Component__invalidateTeamVivoxChannel", 
    "_TeamInfoComp7Component__onJoinedVoipChannel", 
    "_TeamInfoComp7Component__onLeftVoipChannel", 
    "_TeamInfoComp7Component__sessionProvider", 
    "_TeamInfoComp7Component__updateCandidatesForBan", 
    "_TeamInfoComp7Component__updatePlayersChoiceForBan", 
    "_TeamInfoComp7Component__updateVehicleBanEndTime", 
    "_TeamInfoComp7Component__updateVehiclePrepickEndTime", 
    "_TeamInfoComp7Component__updateVivoxPresence", 
    "_TeamInfoComp7Component__updateVoipConnection", 
    "_onAvatarReady", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_banVotingStates", 
    "set_candidatesForBan", 
    "set_endPrepickTime", 
    "set_endVotingTime", 
    "set_roleSkillLevels", 
    "set_teamVivoxChannel"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__getVehicleBanCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__invalidateRoleSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Security and Validation

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__invalidateTeamVivoxChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__onJoinedVoipChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__onLeftVoipChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateCandidatesForBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updatePlayersChoiceForBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVehicleBanEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVehiclePrepickEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVivoxPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVoipConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### TeamInfoComp7Component.TeamInfoComp7Component._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component.set_banVotingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component.set_candidatesForBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component.set_endPrepickTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component.set_endVotingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component.set_roleSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### TeamInfoComp7Component.TeamInfoComp7Component.set_teamVivoxChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoComp7Component.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- TeamInfoComp7Component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- TeamInfoComp7Component.Comp7CoreKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- TeamInfoComp7Component.Comp7CoreKeys - **DECLARES_METHOD** -> TeamInfoComp7Component.Comp7CoreKeys._member_type_ (Runtime class dictionary)
- TeamInfoComp7Component.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TeamInfoComp7Component.DynamicScriptComponent - **DECLARES_METHOD** -> TeamInfoComp7Component.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- TeamInfoComp7Component.DynamicScriptComponent - **DECLARES_METHOD** -> TeamInfoComp7Component.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- TeamInfoComp7Component.DynamicScriptComponent - **DECLARES_PROPERTY** -> TeamInfoComp7Component.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- TeamInfoComp7Component.DynamicScriptComponent - **DECLARES_PROPERTY** -> TeamInfoComp7Component.DynamicScriptComponent.spaceID (Runtime property descriptor)
- TeamInfoComp7Component.DynamicScriptComponent - **DECLARES_METHOD** -> TeamInfoComp7Component.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- TeamInfoComp7Component.DynamicScriptComponent - **DECLARES_PROPERTY** -> TeamInfoComp7Component.DynamicScriptComponent.keyName (Runtime property descriptor)
- TeamInfoComp7Component.DynamicScriptComponent - **DECLARES_METHOD** -> TeamInfoComp7Component.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- TeamInfoComp7Component.DynamicScriptComponent - **DECLARES_PROPERTY** -> TeamInfoComp7Component.DynamicScriptComponent._isValid (Runtime property descriptor)
- TeamInfoComp7Component.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- TeamInfoComp7Component.CallbackDelayer - **DECLARES_METHOD** -> TeamInfoComp7Component.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- TeamInfoComp7Component.CallbackDelayer - **DECLARES_METHOD** -> TeamInfoComp7Component.CallbackDelayer.delayCallback (Runtime class dictionary)
- TeamInfoComp7Component.CallbackDelayer - **DECLARES_METHOD** -> TeamInfoComp7Component.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- TeamInfoComp7Component.CallbackDelayer - **DECLARES_METHOD** -> TeamInfoComp7Component.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- TeamInfoComp7Component.CallbackDelayer - **DECLARES_METHOD** -> TeamInfoComp7Component.CallbackDelayer.destroy (Runtime class dictionary)
- TeamInfoComp7Component.CallbackDelayer - **DECLARES_METHOD** -> TeamInfoComp7Component.CallbackDelayer.stopCallback (Runtime class dictionary)
- TeamInfoComp7Component.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- TeamInfoComp7Component.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- TeamInfoComp7Component - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- TeamInfoComp7Component - **IMPORTS** -> typing (Runtime module namespace reference)
- TeamInfoComp7Component.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoComp7Component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoComp7Component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoComp7Component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.start (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.exit (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoComp7Component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.stop (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoComp7Component.IBattleSessionProvider.shared (Runtime property descriptor)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoComp7Component.IBattleSessionProvider.invitations (Runtime property descriptor)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoComp7Component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVehiclePrepickEndTime (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVivoxPresence (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component.set_candidatesForBan (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVoipConnection (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVehicleBanEndTime (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__invalidateRoleSkillLevels (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component.set_endVotingTime (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateCandidatesForBan (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component.set_endPrepickTime (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__onJoinedVoipChannel (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component._onAvatarReady (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component.set_teamVivoxChannel (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component.onEnterWorld (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__onLeftVoipChannel (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updatePlayersChoiceForBan (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component.onLeaveWorld (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component.set_banVotingStates (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__getVehicleBanCtrl (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component.set_roleSkillLevels (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component - **DECLARES_METHOD** -> TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__invalidateTeamVivoxChannel (Runtime class dictionary)
- TeamInfoComp7Component - **IMPORTS** -> VOIP (Runtime module namespace reference)