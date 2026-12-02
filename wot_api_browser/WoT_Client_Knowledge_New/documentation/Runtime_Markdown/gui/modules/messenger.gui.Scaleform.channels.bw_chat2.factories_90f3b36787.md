# messenger.gui.Scaleform.channels.bw_chat2.factories

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.channels.bw_chat2.factories
- **Objects:** 93
- **Updated:** 2026-12-02 11:21:48

## Objects

### messenger.gui.Scaleform.channels.bw_chat2.factories

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/channels/bw_chat2/factories.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BATTLE_CHANNEL", 
    "BattleControllersFactory", 
    "CHAT_TYPE", 
    "ChannelsStorage", 
    "GFChannelController", 
    "IBattleSessionProvider", 
    "IControllerFactory", 
    "LobbyControllersFactory", 
    "MessengerStorageDescriptor", 
    "PREBATTLE_TYPE", 
    "absolute_import", 
    "battle_controllers", 
    "collectBattleChanelController", 
    "dependency", 
    "find_criteria", 
    "guiType", 
    "lobby_controllers", 
    "registerBattleChanelController"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL._ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_ITEM(initFlag, name, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL.isInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "channelsStorage", 
    "factory", 
    "init"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.CHAT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ARENA", 
    "UNIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ChannelsStorage__channels", 
    "_getCachedData", 
    "_setCachedData", 
    "addChannel", 
    "all", 
    "clear", 
    "getChannel", 
    "getChannelByCriteria", 
    "getChannelsByCriteria", 
    "removeChannel"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_GFChannelController__addMessageToView", 
    "_GFChannelController__formatText", 
    "_GFChannelController__notifyViews", 
    "_addListeners", 
    "_broadcast", 
    "_fireInitEvent", 
    "_getChat", 
    "_onConnectStateChanged", 
    "_removeListeners", 
    "addMessage", 
    "addToSubscribedList", 
    "canSendMessage", 
    "clear", 
    "deactivate", 
    "fireInitEvent", 
    "getChannel", 
    "getClientID", 
    "getHistory", 
    "getSubscribedViews", 
    "proto", 
    "removeFromSubscribedList", 
    "removeView", 
    "sendCommand", 
    "sendMessage", 
    "setHistory"
  ], 
  "bases": [
    "messenger.gui.interfaces.IChannelController"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._GFChannelController__addMessageToView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._GFChannelController__formatText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._GFChannelController__notifyViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._fireInitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._getChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._onConnectStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.addMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.addToSubscribedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.canSendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.deactivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.fireInitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getSubscribedViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.removeFromSubscribedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.sendCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.setHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider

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

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Damage and Destruction, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, Controls and Input

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, Security and Validation

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, Replays and Battle Recording

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Damage and Destruction, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Visual Effects, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Ballistics and Shells, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "factory", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "channelsStorage", 
    "factory", 
    "init"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.MessengerStorageDescriptor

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### messenger.gui.Scaleform.channels.bw_chat2.factories.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.MessengerStorageDescriptor"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### messenger.gui.Scaleform.channels.bw_chat2.factories.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.collectBattleChanelController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleChanelType, guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.guiType

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.factories.registerBattleChanelController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, battleChanelType, controller)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory - **INHERITS** -> messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories - **IMPORTS** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL._ITEM (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory - **INHERITS** -> messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **INHERITS** -> messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.removeFromSubscribedList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.addToSubscribedList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._GFChannelController__formatText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._getChat (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._GFChannelController__notifyViews (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getSubscribedViews (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getClientID (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._GFChannelController__addMessageToView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.sendCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._onConnectStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.CHAT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories - **IMPORTS** -> messenger.proto.bw_chat2.find_criteria (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.factories - **IMPORTS** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.dynamic (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.battleCache (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.start (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.exit (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.stop (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.shared (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.invitations (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.getCtx (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)