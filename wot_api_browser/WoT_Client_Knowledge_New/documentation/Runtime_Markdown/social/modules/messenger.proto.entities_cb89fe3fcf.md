# messenger.proto.entities

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Social Features and Communication
- **Identifier:** REPL://module/messenger.proto.entities
- **Objects:** 286
- **Updated:** 2026-12-02 11:21:57

## Objects

### messenger.proto.entities

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/entities.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BattleUserEntity", 
    "ChannelEntity", 
    "ChannelEvents", 
    "ChatEntity", 
    "ClanInfo", 
    "CurrentBattleUserEntity", 
    "CurrentLobbyUserEntity", 
    "GAME_ONLINE_STATUS", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "LobbyUserEntity", 
    "MESSAGES_HISTORY_MAX_LEN", 
    "MESSENGER_COMMAND_TYPE", 
    "MemberEntity", 
    "MemberEvents", 
    "MessengerStorageDescriptor", 
    "OutChatCommand", 
    "PRIMARY_CHANNEL_ORDER", 
    "ReceivedBattleChatCommand", 
    "ReceivedUnitChatCommand", 
    "ReprInjector", 
    "SequenceIDGenerator", 
    "SharedUserEntity", 
    "USER_DEFAULT_NAME_PREFIX", 
    "USER_GUI_TYPE", 
    "USER_TAG", 
    "UserEntity", 
    "UserEntityScope", 
    "UsersStorage", 
    "_ChatCommand", 
    "_g_namesGenerator", 
    "_generateUserName", 
    "absolute_import", 
    "dependency", 
    "deque", 
    "i18n", 
    "listvalues", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.BattleUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getScope", 
    "_sessionProvider", 
    "getFullName", 
    "setSharedProps"
  ], 
  "bases": [
    "messenger.proto.entities.UserEntity"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.BattleUserEntity._getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.BattleUserEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.BattleUserEntity.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.BattleUserEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.BattleUserEntity.setSharedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.BattleUserEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_clientID", 
    "_data", 
    "_history", 
    "_isJoined", 
    "_members", 
    "_onMemberStatusChanged", 
    "_unreadMessages", 
    "addMembers", 
    "addMessage", 
    "addUnreadMessage", 
    "clear", 
    "clearHistory", 
    "clearMembers", 
    "clearUnreadMessages", 
    "getClientID", 
    "getFullName", 
    "getHistory", 
    "getMember", 
    "getMembers", 
    "getName", 
    "getPrebattleType", 
    "getPrimaryOrder", 
    "getProtoData", 
    "getUnreadMessages", 
    "hasMember", 
    "haveMembers", 
    "isBattle", 
    "isJoined", 
    "isLazy", 
    "isMessageShown", 
    "isPrebattle", 
    "isPrivate", 
    "isSystem", 
    "removeMembers", 
    "setClientID", 
    "setJoined", 
    "setMessageShown", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity", 
    "messenger.proto.events.ChannelEvents"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity._onMemberStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, member)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.addMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.addUnreadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.clearHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.clearMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.clearUnreadMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.getHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.getMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.getMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.getPrimaryOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.getProtoData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.getUnreadMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.hasMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.haveMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.isBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.isJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.isLazy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.isMessageShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.isPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.isPrivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.isSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Platform and System Integration

### messenger.proto.entities.ChannelEntity.removeMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, membersIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.setClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.setJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isJoined)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.setMessageShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChannelEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChannelEvents__eventManager", 
    "clear", 
    "onChannelInfoUpdated", 
    "onConnectStateChanged", 
    "onMemberStatusChanged", 
    "onMembersListChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.entities.ChannelEvents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChannelEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.entities.ChatEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getID", 
    "getPersistentState", 
    "getProtoType", 
    "setPersistentState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChatEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChatEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChatEntity.getPersistentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChatEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChatEntity.getProtoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChatEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ChatEntity.setPersistentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ChatEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.ClanInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "abbrev", 
    "clear", 
    "dbID", 
    "isInClan", 
    "role", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### messenger.proto.entities.ClanInfo.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### messenger.proto.entities.ClanInfo.isInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### messenger.proto.entities.ClanInfo.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### messenger.proto.entities.CurrentBattleUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getGuiType", 
    "getTags", 
    "isCurrentPlayer"
  ], 
  "bases": [
    "messenger.proto.entities.BattleUserEntity"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.CurrentBattleUserEntity.getGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.CurrentBattleUserEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.CurrentBattleUserEntity.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.CurrentBattleUserEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.CurrentBattleUserEntity.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.CurrentBattleUserEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.CurrentLobbyUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getGuiType", 
    "getTags", 
    "isCurrentPlayer", 
    "isOnline"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.CurrentLobbyUserEntity.getGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.CurrentLobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.CurrentLobbyUserEntity.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.CurrentLobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.CurrentLobbyUserEntity.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.CurrentLobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.CurrentLobbyUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.CurrentLobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.GAME_ONLINE_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IN_CLAN_CHAT", 
    "IN_SEARCH", 
    "ONLINE", 
    "UNDEFINED", 
    "addBit", 
    "removeBit", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.GAME_ONLINE_STATUS.addBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.GAME_ONLINE_STATUS"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.GAME_ONLINE_STATUS.removeBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.GAME_ONLINE_STATUS"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.GAME_ONLINE_STATUS.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.GAME_ONLINE_STATUS"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### messenger.proto.entities.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### messenger.proto.entities.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### messenger.proto.entities.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.entities.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### messenger.proto.entities.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### messenger.proto.entities.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### messenger.proto.entities.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### messenger.proto.entities.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### messenger.proto.entities.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### messenger.proto.entities.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### messenger.proto.entities.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### messenger.proto.entities.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### messenger.proto.entities.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### messenger.proto.entities.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### messenger.proto.entities.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### messenger.proto.entities.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.entities.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities.LobbyUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_clanInfo", 
    "_getScope", 
    "_globalRating", 
    "_lobbyContext", 
    "_note", 
    "clear", 
    "getClanAbbrev", 
    "getClanInfo", 
    "getClanRole", 
    "getClientInfo", 
    "getFullName", 
    "getGOS", 
    "getGlobalRating", 
    "getGroups", 
    "getNote", 
    "getResourceID", 
    "hasValidRating", 
    "isOnline", 
    "setSharedProps", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.UserEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity._getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.getClanRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.getClientInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.getGOS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.getGlobalRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.getNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.getResourceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Resources and Configuration

### messenger.proto.entities.LobbyUserEntity.hasValidRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.setSharedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.LobbyUserEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.MESSAGES_HISTORY_MAX_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.MESSENGER_COMMAND_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ADMIN", 
    "BATTLE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.MemberEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_memberID", 
    "_nickName", 
    "_status", 
    "getDatabaseID", 
    "getFullName", 
    "getID", 
    "getName", 
    "getStatus", 
    "isOnline", 
    "lobbyContext", 
    "setStatus", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity", 
    "messenger.proto.events.MemberEvents"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.MemberEntity.getDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.MemberEntity.getFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.MemberEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.MemberEntity.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.MemberEntity.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.MemberEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.MemberEntity.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.MemberEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.MemberEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MemberEvents__eventManager", 
    "clear", 
    "onMemberStatusChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.entities.MemberEvents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.MemberEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.entities.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### messenger.proto.entities.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### messenger.proto.entities.OutChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.PRIMARY_CHANNEL_ORDER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLAN", 
    "LAZY", 
    "OTHER", 
    "SYSTEM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_getCommandSenderVehMarker", 
    "_getCommandVehMarker", 
    "_getSoundNotification", 
    "getCellIndex", 
    "getCommandText", 
    "getCommandType", 
    "getFirstTargetID", 
    "getPosition3D", 
    "getSecondTargetID", 
    "getSenderID", 
    "getSenderVehMarker", 
    "getSoundEventName", 
    "getVehMarker", 
    "getVehMarkers", 
    "hasTarget", 
    "isIgnored", 
    "isMsgOnMarker", 
    "isOnMinimap", 
    "isPrivate", 
    "isPublic", 
    "isReceiver", 
    "isSender", 
    "messageOnMarker", 
    "showMarkerForReceiver", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand._getCommandSenderVehMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.entities.ReceivedBattleChatCommand._getCommandVehMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.entities.ReceivedBattleChatCommand._getSoundNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.getCellIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand.getCommandText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.entities.ReceivedBattleChatCommand.getCommandType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand.getFirstTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand.getPosition3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand.getSecondTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand.getSenderID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand.getSenderVehMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.entities.ReceivedBattleChatCommand.getSoundEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, useSoundNotification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### messenger.proto.entities.ReceivedBattleChatCommand.getVehMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.entities.ReceivedBattleChatCommand.getVehMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.entities.ReceivedBattleChatCommand.hasTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand.isIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand.isMsgOnMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.entities.ReceivedBattleChatCommand.isOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.entities.ReceivedBattleChatCommand.isPrivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand.isPublic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand.isReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand.isSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.entities.ReceivedBattleChatCommand.messageOnMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.entities.ReceivedBattleChatCommand.showMarkerForReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.entities.ReceivedUnitChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.SharedUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.SharedUserEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.SharedUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.SharedUserEntity.getGOS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.SharedUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.SharedUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.SharedUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.SharedUserEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.SharedUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.USER_DEFAULT_NAME_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

#settings:defaultNamePrefix

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.USER_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BREAKER", 
    "CURRENT_PLAYER", 
    "FRIEND", 
    "IGNORED", 
    "OTHER", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.USER_TAG"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.USER_TAG"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.USER_TAG"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.USER_TAG"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_getScope", 
    "_name", 
    "_scope", 
    "_tags", 
    "_userID", 
    "addTags", 
    "clear", 
    "getFullName", 
    "getGuiType", 
    "getID", 
    "getName", 
    "getScope", 
    "getStorageKey", 
    "getTags", 
    "hasValidName", 
    "isCurrentPlayer", 
    "isFriend", 
    "isIgnored", 
    "isMuted", 
    "isTemporaryIgnored", 
    "removeTags", 
    "setSharedProps", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity._getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.addTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.getGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.getStorageKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.hasValidName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.isFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.isIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.isMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.isTemporaryIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.removeTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.setSharedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UserEntityScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### messenger.proto.entities.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.entities.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.entities.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### messenger.proto.entities.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### messenger.proto.entities.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### messenger.proto.entities.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities._ChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_clientID", 
    "_protoData", 
    "getClientID", 
    "getCommandText", 
    "getCommandType", 
    "getProtoData", 
    "setClientID"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities._ChatCommand.getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities._ChatCommand"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.entities._ChatCommand.getCommandText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities._ChatCommand"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.entities._ChatCommand.getCommandType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities._ChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities._ChatCommand.getProtoData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities._ChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities._ChatCommand.setClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities._ChatCommand"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.entities._g_namesGenerator

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities._generateUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.deque"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.deque"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.deque"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.deque"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.deque"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.deque"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.deque"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.deque"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.deque"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.deque"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.entities.deque"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.entities.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- messenger.proto.entities.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.deque - **DECLARES_METHOD** -> messenger.proto.entities.deque.extend (Runtime class dictionary)
- messenger.proto.entities.deque - **DECLARES_METHOD** -> messenger.proto.entities.deque.appendleft (Runtime class dictionary)
- messenger.proto.entities.deque - **DECLARES_METHOD** -> messenger.proto.entities.deque.popleft (Runtime class dictionary)
- messenger.proto.entities.deque - **DECLARES_METHOD** -> messenger.proto.entities.deque.pop (Runtime class dictionary)
- messenger.proto.entities.deque - **DECLARES_METHOD** -> messenger.proto.entities.deque.remove (Runtime class dictionary)
- messenger.proto.entities.deque - **DECLARES_METHOD** -> messenger.proto.entities.deque.append (Runtime class dictionary)
- messenger.proto.entities.deque - **DECLARES_METHOD** -> messenger.proto.entities.deque.reverse (Runtime class dictionary)
- messenger.proto.entities.deque - **DECLARES_METHOD** -> messenger.proto.entities.deque.count (Runtime class dictionary)
- messenger.proto.entities.deque - **DECLARES_METHOD** -> messenger.proto.entities.deque.rotate (Runtime class dictionary)
- messenger.proto.entities.deque - **DECLARES_METHOD** -> messenger.proto.entities.deque.clear (Runtime class dictionary)
- messenger.proto.entities.deque - **DECLARES_METHOD** -> messenger.proto.entities.deque.extendleft (Runtime class dictionary)
- messenger.proto.entities - **EXPOSES_RUNTIME_INSTANCE** -> ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- messenger.proto.entities.ChannelEntity - **INHERITS** -> messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.entities.ChannelEntity - **INHERITS** -> messenger.proto.events.ChannelEvents (Runtime class __bases__)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.hasMember (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.isMessageShown (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.getMembers (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.addMembers (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.isJoined (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.removeMembers (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.getName (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.setClientID (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.getFullName (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.isPrivate (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.getClientID (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.isBattle (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.setJoined (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.clearMembers (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.isPrebattle (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.update (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.clearUnreadMessages (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.getPrebattleType (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity._onMemberStatusChanged (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.getUnreadMessages (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.isSystem (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.addMessage (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.haveMembers (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.clear (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.getHistory (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.clearHistory (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.getMember (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.addUnreadMessage (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.isLazy (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.getPrimaryOrder (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.getProtoData (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEntity.setMessageShown (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **INHERITS** -> messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.isOnMinimap (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.getCommandText (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.getSenderVehMarker (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.isPublic (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.getSecondTargetID (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.isMsgOnMarker (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.getCommandType (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.hasTarget (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.isSender (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand._getCommandVehMarker (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.isPrivate (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.isReceiver (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.getSoundEventName (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.getVehMarkers (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.getFirstTargetID (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.isIgnored (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.getPosition3D (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand._getCommandSenderVehMarker (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.messageOnMarker (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.getCellIndex (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand._getSoundNotification (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.getSenderID (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.showMarkerForReceiver (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.entities.ReceivedBattleChatCommand.getVehMarker (Runtime class dictionary)
- messenger.proto.entities.MemberEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.MemberEvents - **DECLARES_METHOD** -> messenger.proto.entities.MemberEvents.clear (Runtime class dictionary)
- messenger.proto.entities._ChatCommand - **INHERITS** -> messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.entities._ChatCommand - **DECLARES_METHOD** -> messenger.proto.entities._ChatCommand.getCommandText (Runtime class dictionary)
- messenger.proto.entities._ChatCommand - **DECLARES_METHOD** -> messenger.proto.entities._ChatCommand.setClientID (Runtime class dictionary)
- messenger.proto.entities._ChatCommand - **DECLARES_METHOD** -> messenger.proto.entities._ChatCommand.getCommandType (Runtime class dictionary)
- messenger.proto.entities._ChatCommand - **DECLARES_METHOD** -> messenger.proto.entities._ChatCommand.getClientID (Runtime class dictionary)
- messenger.proto.entities._ChatCommand - **DECLARES_METHOD** -> messenger.proto.entities._ChatCommand.getProtoData (Runtime class dictionary)
- messenger.proto.entities - **IMPORTS** -> typing (Runtime module namespace reference)
- messenger.proto.entities.ChatEntity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.ChatEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChatEntity.getPersistentState (Runtime class dictionary)
- messenger.proto.entities.ChatEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChatEntity.getID (Runtime class dictionary)
- messenger.proto.entities.ChatEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChatEntity.setPersistentState (Runtime class dictionary)
- messenger.proto.entities.ChatEntity - **DECLARES_METHOD** -> messenger.proto.entities.ChatEntity.getProtoType (Runtime class dictionary)
- messenger.proto.entities.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.ReprInjector - **DECLARES_METHOD** -> messenger.proto.entities.ReprInjector.simple (Runtime class dictionary)
- messenger.proto.entities.ReprInjector - **DECLARES_METHOD** -> messenger.proto.entities.ReprInjector.withParent (Runtime class dictionary)
- messenger.proto.entities.GAME_ONLINE_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.proto.entities.GAME_ONLINE_STATUS.removeBit (Runtime class dictionary)
- messenger.proto.entities.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.proto.entities.GAME_ONLINE_STATUS.update (Runtime class dictionary)
- messenger.proto.entities.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.proto.entities.GAME_ONLINE_STATUS.addBit (Runtime class dictionary)
- messenger.proto.entities.CurrentBattleUserEntity - **INHERITS** -> messenger.proto.entities.BattleUserEntity (Runtime class __bases__)
- messenger.proto.entities.CurrentBattleUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.CurrentBattleUserEntity.getTags (Runtime class dictionary)
- messenger.proto.entities.CurrentBattleUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.CurrentBattleUserEntity.getGuiType (Runtime class dictionary)
- messenger.proto.entities.CurrentBattleUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.CurrentBattleUserEntity.isCurrentPlayer (Runtime class dictionary)
- messenger.proto.entities.SharedUserEntity - **INHERITS** -> messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.entities.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.SharedUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.entities.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.SharedUserEntity.clear (Runtime class dictionary)
- messenger.proto.entities.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.SharedUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.entities.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.SharedUserEntity.update (Runtime class dictionary)
- messenger.proto.entities.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.SequenceIDGenerator - **DECLARES_PROPERTY** -> messenger.proto.entities.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- messenger.proto.entities.SequenceIDGenerator - **DECLARES_METHOD** -> messenger.proto.entities.SequenceIDGenerator.max (Runtime class dictionary)
- messenger.proto.entities.SequenceIDGenerator - **DECLARES_METHOD** -> messenger.proto.entities.SequenceIDGenerator.clear (Runtime class dictionary)
- messenger.proto.entities.SequenceIDGenerator - **DECLARES_METHOD** -> messenger.proto.entities.SequenceIDGenerator.next (Runtime class dictionary)
- messenger.proto.entities.SequenceIDGenerator - **DECLARES_PROPERTY** -> messenger.proto.entities.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- messenger.proto.entities - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- messenger.proto.entities.OutChatCommand - **INHERITS** -> messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.entities.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.USER_TAG - **DECLARES_METHOD** -> messenger.proto.entities.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.entities.USER_TAG - **DECLARES_METHOD** -> messenger.proto.entities.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.entities.USER_TAG - **DECLARES_METHOD** -> messenger.proto.entities.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.entities.USER_TAG - **DECLARES_METHOD** -> messenger.proto.entities.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.entities.PRIMARY_CHANNEL_ORDER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.CurrentLobbyUserEntity - **INHERITS** -> messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.entities.CurrentLobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.CurrentLobbyUserEntity.getTags (Runtime class dictionary)
- messenger.proto.entities.CurrentLobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.CurrentLobbyUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.entities.CurrentLobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.CurrentLobbyUserEntity.isCurrentPlayer (Runtime class dictionary)
- messenger.proto.entities.CurrentLobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.CurrentLobbyUserEntity.getGuiType (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **INHERITS** -> messenger.proto.entities.UserEntity (Runtime class __bases__)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.getGlobalRating (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.getGroups (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.update (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.getNote (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.getClanAbbrev (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.getResourceID (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.getClanRole (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity._getScope (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.hasValidRating (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.getClientInfo (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.clear (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.getFullName (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.getClanInfo (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.LobbyUserEntity.setSharedProps (Runtime class dictionary)
- messenger.proto.entities.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.entities.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.proto.entities.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.entities.UserEntityScope - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.proto.entities.MESSENGER_COMMAND_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.all (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.entities.UsersStorage - **DECLARES_METHOD** -> messenger.proto.entities.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **INHERITS** -> messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.getScope (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.isTemporaryIgnored (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.addTags (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.isIgnored (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.update (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.getID (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity._getScope (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.isCurrentPlayer (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.getTags (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.removeTags (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.getGuiType (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.isFriend (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.clear (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.hasValidName (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.setSharedProps (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.isMuted (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.getFullName (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.getStorageKey (Runtime class dictionary)
- messenger.proto.entities.UserEntity - **DECLARES_METHOD** -> messenger.proto.entities.UserEntity.getName (Runtime class dictionary)
- messenger.proto.entities - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.proto.entities.ReceivedUnitChatCommand - **INHERITS** -> messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.entities.MemberEntity - **INHERITS** -> messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.entities.MemberEntity - **INHERITS** -> messenger.proto.events.MemberEvents (Runtime class __bases__)
- messenger.proto.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.entities.MemberEntity.isOnline (Runtime class dictionary)
- messenger.proto.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.entities.MemberEntity.getName (Runtime class dictionary)
- messenger.proto.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.entities.MemberEntity.getStatus (Runtime class dictionary)
- messenger.proto.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.entities.MemberEntity.update (Runtime class dictionary)
- messenger.proto.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.entities.MemberEntity.getID (Runtime class dictionary)
- messenger.proto.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.entities.MemberEntity.setStatus (Runtime class dictionary)
- messenger.proto.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.entities.MemberEntity.getDatabaseID (Runtime class dictionary)
- messenger.proto.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.entities.MemberEntity.getFullName (Runtime class dictionary)
- messenger.proto.entities.ClanInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.ClanInfo - **DECLARES_METHOD** -> messenger.proto.entities.ClanInfo.isInClan (Runtime class dictionary)
- messenger.proto.entities.ClanInfo - **DECLARES_METHOD** -> messenger.proto.entities.ClanInfo.clear (Runtime class dictionary)
- messenger.proto.entities.ClanInfo - **DECLARES_METHOD** -> messenger.proto.entities.ClanInfo.update (Runtime class dictionary)
- messenger.proto.entities.BattleUserEntity - **INHERITS** -> messenger.proto.entities.UserEntity (Runtime class __bases__)
- messenger.proto.entities.BattleUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.BattleUserEntity.getFullName (Runtime class dictionary)
- messenger.proto.entities.BattleUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.BattleUserEntity._getScope (Runtime class dictionary)
- messenger.proto.entities.BattleUserEntity - **DECLARES_METHOD** -> messenger.proto.entities.BattleUserEntity.setSharedProps (Runtime class dictionary)
- messenger.proto.entities.ChannelEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.ChannelEvents - **DECLARES_METHOD** -> messenger.proto.entities.ChannelEvents.clear (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.proto.entities.IBattleSessionProvider.dynamic (Runtime property descriptor)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.proto.entities.IBattleSessionProvider.battleCache (Runtime property descriptor)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.proto.entities.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.start (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.exit (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.proto.entities.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.stop (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.proto.entities.IBattleSessionProvider.shared (Runtime property descriptor)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.proto.entities.IBattleSessionProvider.invitations (Runtime property descriptor)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.getCtx (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.entities.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- messenger.proto.entities.USER_GUI_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.getCredentials (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.getRegionCode (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.getServerSettings (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_PROPERTY** -> messenger.proto.entities.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.isAccountComplete (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.getPeripheryName (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.setCredentials (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.update (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.setServerSettings (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.setAccountComplete (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.getBattlesCount (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.clear (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.getGuiCtx (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext - **DECLARES_PROPERTY** -> messenger.proto.entities.ILobbyContext.collectUiStats (Runtime property descriptor)
- messenger.proto.entities.ILobbyContext - **DECLARES_METHOD** -> messenger.proto.entities.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)