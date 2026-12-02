# Account

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Account
- **Objects:** 350
- **Updated:** 2026-12-02 10:56:34

## Objects

### Account

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/Account.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 112, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GAMEPLAY_MASK_DEFAULT", 
    "ARENA_GUI_TYPE", 
    "Account", 
    "AccountCommands", 
    "AccountInputHandler", 
    "AccountSyncData", 
    "Achievements20", 
    "BattlePassManager", 
    "BattleResultsCache", 
    "BigWorld", 
    "Challenges", 
    "ClientBattleRoyale", 
    "ClientChat", 
    "ClientGlobalMap", 
    "ClientGoodies", 
    "ClientInvitations", 
    "ClientPrebattle", 
    "ClientUnitBrowser", 
    "ClientUnitMgr", 
    "ContactInfo", 
    "CrewAccountController", 
    "CustomFilesCache", 
    "DogTags", 
    "DossierCache", 
    "ENABLE_FREE_PREMIUM_CREW", 
    "EVENT_CLIENT_DATA", 
    "Event", 
    "FestivityManager", 
    "GameRestrictions", 
    "GiftSystem", 
    "IConnectionManager", 
    "IHangarSpace", 
    "ILobbyContext", 
    "IntUserSettings", 
    "Inventory", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MapsTraining", 
    "MessengerEntry", 
    "NotificationItem", 
    "OffersSyncData", 
    "PREBATTLE_INVITE_STATUS", 
    "PREBATTLE_TYPE", 
    "PetSystem", 
    "PlayerAccount", 
    "QUEUE_TYPE", 
    "QuestProgress", 
    "RangeStreamIDCallbacks", 
    "SPAFlags", 
    "STREAM_ID_CHAT_MAX", 
    "STREAM_ID_CHAT_MIN", 
    "SessionStatistics", 
    "Shop", 
    "SoftException", 
    "Stats", 
    "StreamData", 
    "TelecomRentals", 
    "TradeIn", 
    "Winback", 
    "_AccountRepository", 
    "_CLIENT_SERVER_VERSION", 
    "_ClientCommandProxy", 
    "_isInt", 
    "_isIntList", 
    "_isList", 
    "_isStr", 
    "_isStrList", 
    "_logger", 
    "absolute_import", 
    "chatManager", 
    "client_anonymizer", 
    "client_badges", 
    "client_blueprints", 
    "client_epic_meta_game", 
    "client_ranked", 
    "client_recycle_bin", 
    "copy", 
    "delAccountRepository", 
    "dependency", 
    "events", 
    "g_accountRepository", 
    "g_clanCache", 
    "g_offlineMapCreator", 
    "g_wgncProvider", 
    "getSchemaManager", 
    "isDeveloperFunc", 
    "logging", 
    "long", 
    "namedtuple", 
    "pickle", 
    "prbEntityProperty", 
    "readClientServerVersion", 
    "synchronizeDicts", 
    "tankmen", 
    "tokens", 
    "typing", 
    "uniprof", 
    "vehicle_rotation", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "zlib"
  ]
}

### Account.Account

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 173, 
  "attribute_names": [
    "_PlayerAccount__cancelCommands", 
    "_PlayerAccount__doCmd", 
    "_PlayerAccount__getRequestID", 
    "_PlayerAccount__onStreamCompletePredef", 
    "_doCmdInt", 
    "_doCmdInt2", 
    "_doCmdInt2Str", 
    "_doCmdInt3", 
    "_doCmdInt3Str", 
    "_doCmdInt4", 
    "_doCmdIntArr", 
    "_doCmdIntArrStrArr", 
    "_doCmdIntStr", 
    "_doCmdIntStrArr", 
    "_doCmdNoArgs", 
    "_doCmdStr", 
    "_doCmdStrArr", 
    "_initTimeCorrection", 
    "_prbEntity", 
    "_subscribeForStream", 
    "_synchronizeCacheDict", 
    "_synchronizeCacheSimpleValue", 
    "_synchronizeDisabledPersonalMissions", 
    "_synchronizeEventNotifications", 
    "_synchronizeServerSettings", 
    "_update", 
    "activateClanBooster", 
    "activateGoodie", 
    "activatePersonalMissionsSeason", 
    "addBlueprintFragment", 
    "addCrewBooks", 
    "addEquipment", 
    "banUnbanUser", 
    "changeEventEnqueueData", 
    "connectionMgr", 
    "createArenaFromQueue", 
    "deactivateClanBoosters", 
    "dequeueEventBattles", 
    "dequeueMapbox", 
    "dequeueMapsTraininig", 
    "dequeueRandom", 
    "dequeueRanked", 
    "dequeueWinback", 
    "dismountEnhancement", 
    "doActions", 
    "enqueueEventBattles", 
    "enqueueMapbox", 
    "enqueueMapsTraininig", 
    "enqueueRandom", 
    "enqueueRanked", 
    "enqueueWinback", 
    "exchangeBlueprintsSale", 
    "flushArenaRelations", 
    "getPersonalMissionReward", 
    "getPersonalMissionsQuestRewards", 
    "getServerSettings", 
    "getUnpackedEventsData", 
    "handleKeyEvent", 
    "hangarSpace", 
    "isInBattleQueue", 
    "lobbyContext", 
    "logUXEvents", 
    "logXMPPEvents", 
    "makeDenunciation", 
    "messenger_onActionByServer_chat2", 
    "objectsSelectionEnabled", 
    "onArenaCreated", 
    "onArenaJoinFailure", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCenterIsLongDisconnected", 
    "onClanInfoReceived", 
    "onCmdResponse", 
    "onCmdResponseExt", 
    "onDequeued", 
    "onEnqueueFailure", 
    "onEnqueued", 
    "onGlobalMapReply", 
    "onGlobalMapUpdate", 
    "onIGRTypeChanged", 
    "onKickedFromArena", 
    "onKickedFromPrebattle", 
    "onKickedFromQueue", 
    "onKickedFromServer", 
    "onPrebattleJoinFailure", 
    "onPrebattleJoined", 
    "onPrebattleLeft", 
    "onSendPrebattleInvites", 
    "onStreamComplete", 
    "onTokenReceived", 
    "onUnitBrowserError", 
    "onUnitBrowserResultsSet", 
    "onUnitBrowserResultsUpdate", 
    "onUnitCallOk", 
    "onUnitError", 
    "onUnitNotify", 
    "onUnitUpdate", 
    "pausePersonalMissions", 
    "pawnFreeAwardList", 
    "prb_acceptInvite", 
    "prb_assign", 
    "prb_assignGroup", 
    "prb_changeArena", 
    "prb_changeArenaVoip", 
    "prb_changeComment", 
    "prb_changeGameplaysMask", 
    "prb_changeOpenStatus", 
    "prb_changeRoundLength", 
    "prb_createDev", 
    "prb_createTraining", 
    "prb_declineInvite", 
    "prb_join", 
    "prb_kick", 
    "prb_leave", 
    "prb_notReady", 
    "prb_ready", 
    "prb_sendInvites", 
    "prb_swapGroupsWithinTeam", 
    "prb_swapTeams", 
    "prb_swapTeamsWithinGroup", 
    "prb_teamNotReady", 
    "prb_teamReady", 
    "processInvitations", 
    "receiveActiveArenas", 
    "receiveConversionResults", 
    "receiveMultipleOfferGifts", 
    "receiveNotification", 
    "receiveOfferGift", 
    "receivePrebattleRoster", 
    "receivePrebattles", 
    "receiveQueueInfo", 
    "receiveServerStats", 
    "registerWithPlayerSatisfactionMgr", 
    "reloadShop", 
    "removeEquipment", 
    "removeGoodie", 
    "requestAccountDossier", 
    "requestMapsTrainingInitialConfiguration", 
    "requestPlayerClanInfo", 
    "requestPlayerGlobalRating", 
    "requestPlayerInfo", 
    "requestPlayersGlobalRating", 
    "requestPrebattleRoster", 
    "requestPrebattles", 
    "requestPrebattlesByName", 
    "requestQueueInfo", 
    "requestServerStats", 
    "requestSingleToken", 
    "requestToken", 
    "requestVehicleDossier", 
    "requestWGMBalanceInfo", 
    "resetPersonalMissions", 
    "resyncDossiers", 
    "runQuest", 
    "selectPersonalMissions", 
    "sendNotificationReply", 
    "setEnhancement", 
    "setLanguage", 
    "setOfferBannerSeen", 
    "setServiceRecordCustomizations", 
    "showGUI", 
    "startWatchingReplay", 
    "submitPlayerSatisfactionRating", 
    "targetBlur", 
    "targetFocus", 
    "unlockPostProgressionTree", 
    "update", 
    "updatePrebattle", 
    "verifyFinPassword"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "ClientChat.ClientChat"
  ]
}

### Account.Account._PlayerAccount__cancelCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account._PlayerAccount__doCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doCmdMethod, cmd, callback, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account._PlayerAccount__getRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.Account._doCmdInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int_, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdIntArrStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, intArr, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdIntStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account._subscribeForStream

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Events and Handlers

### Account.Account.activateGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Store and Purchases

### Account.Account.activatePersonalMissionsSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branches, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Missions and Objectives

### Account.Account.dequeueMapbox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.Account.enqueueRandom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.Account.exchangeBlueprintsSale

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account.messenger_onActionByServer_chat2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### Account.Account.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.Account.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reasonCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Battle Logic

### Account.Account.onPrebattleJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Battle Logic

### Account.Account.onPrebattleLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Battle Logic

### Account.Account.onUnitBrowserError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account.pausePersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, personalMissionsIDs, questType, enable, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Missions and Objectives

### Account.Account.prb_changeArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Battle Logic

### Account.Account.prb_changeOpenStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOpened, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account.prb_changeRoundLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roundLength, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account.prb_createDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account.prb_createTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Battle Modes and Scenarios

### Account.Account.prb_notReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account.prb_sendInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Social Features and Communication

### Account.Account.prb_swapTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account.processInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invitations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Platform and System Integration

### Account.Account.receiveConversionResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account.receiveNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Social Features and Communication

### Account.Account.receiveOfferGift

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Store and Purchases

### Account.Account.receivePrebattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Battle Logic

### Account.Account.requestMapsTrainingInitialConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Missions and Objectives

### Account.Account.requestPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.Account.requestPrebattlesByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType, idle, creatorMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### Account.Account.requestQueueInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Missions and Objectives

### Account.Account.requestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.Account.requestVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehTypeCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### Account.Account.resetPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, personalMissionsIDs, questType, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Missions and Objectives

### Account.Account.selectPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, personalMissionsIDs, questType, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Missions and Objectives

### Account.Account.sendNotificationReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificationID, purge, actionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

**Additional Topics:** Social Features and Communication

### Account.Account.setEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID, slot, enhancementID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.Account.targetBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.Account"
}

### Account.BattlePassManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassManager__onGetCacheResponse", 
    "activateChapter", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### Account.BattlePassManager._BattlePassManager__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.BattlePassManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication

### Account.BattlePassManager.activateChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.BattlePassManager"
}

**Additional Topics:** Battle Logic

### Account.BattlePassManager.getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.BattlePassManager"
}

**Additional Topics:** Battle Logic

### Account.BattlePassManager.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.BattlePassManager"
}

**Additional Topics:** Battle Logic

### Account.BattlePassManager.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.BattlePassManager"
}

**Additional Topics:** Battle Logic

### Account.BattlePassManager.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.BattlePassManager"
}

**Additional Topics:** Client-Server Communication, Battle Logic

### Account.DogTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_DogTags__handleResetNotifications", 
    "_DogTags__handleSynchNotifications", 
    "_DogTags__onGetCacheResponse", 
    "_DogTags__onUpdatePlayerDTCmdResponseReceived", 
    "_makeDisplayableDT", 
    "equipDT", 
    "getCache", 
    "getComponentProgress", 
    "getDisplayableDT", 
    "getDisplayableDTForComponents", 
    "getDogTagComponentForAccount", 
    "getSkillData", 
    "getUnlockedComps", 
    "getUnseenComps", 
    "getUnseenCoupledComps", 
    "getUnseenCustomizableComps", 
    "isSynchronized", 
    "lockComponentsDev", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "setProgressDev", 
    "synchronize", 
    "unlockAllComponentsDev", 
    "unlockComponentsDev", 
    "updatePlayerDT", 
    "updateSetting", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.DogTags._DogTags__handleResetNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### Account.DogTags._DogTags__handleSynchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTagsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### Account.DogTags._DogTags__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Client-Server Communication

### Account.DogTags._DogTags__onUpdatePlayerDTCmdResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Client-Server Communication

### Account.DogTags._makeDisplayableDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (clanProfile, playerDT)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.equipDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (background, engraving)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getComponentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Entities and Components, User Interface

### Account.DogTags.getDisplayableDT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getDisplayableDTForComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Entities and Components, User Interface

### Account.DogTags.getDogTagComponentForAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Entities and Components, User Interface

### Account.DogTags.getSkillData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Crew and Skills

### Account.DogTags.getUnlockedComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getUnseenComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getUnseenCoupledComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getUnseenCustomizableComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.isSynchronized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Client-Server Communication

### Account.DogTags.lockComponentsDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Entities and Components, User Interface

### Account.DogTags.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.setProgressDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Client-Server Communication

### Account.DogTags.unlockAllComponentsDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Entities and Components, User Interface

### Account.DogTags.unlockComponentsDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Entities and Components, User Interface

### Account.DogTags.updatePlayerDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backgroundId, engravingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.updateSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showVictimsDogTag, showDogTagToKiller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.DogTags"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### Account.FestivityManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_FestivityManager__onGetCacheResponse", 
    "_FestivityManager__onGetResponse", 
    "_festivityFactory", 
    "get", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.FestivityManager._FestivityManager__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.FestivityManager"
}

**Additional Topics:** Client-Server Communication

### Account.FestivityManager._FestivityManager__onGetResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemName, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.FestivityManager"
}

**Additional Topics:** Client-Server Communication

### Account.FestivityManager.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemName, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.FestivityManager"
}

### Account.FestivityManager.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.FestivityManager"
}

### Account.FestivityManager.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.FestivityManager"
}

### Account.FestivityManager.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.FestivityManager"
}

### Account.FestivityManager.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.FestivityManager"
}

**Additional Topics:** Client-Server Communication

### Account.GiftSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_GiftSystem__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "requestGiftsHistory", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### Account.GiftSystem._GiftSystem__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.GiftSystem"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

### Account.GiftSystem.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.GiftSystem"
}

**Additional Topics:** Platform and System Integration

### Account.GiftSystem.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.GiftSystem"
}

**Additional Topics:** Platform and System Integration

### Account.GiftSystem.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.GiftSystem"
}

**Additional Topics:** Platform and System Integration

### Account.GiftSystem.requestGiftsHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reqEventIds, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.GiftSystem"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### Account.GiftSystem.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.GiftSystem"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

### Account.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### Account.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### Account.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Graphics and Rendering

### Account.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### Account.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### Account.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### Account.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Account.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### Account.MapsTraining

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_MapsTraining__getResult", 
    "_MapsTraining__onGetCacheResponse", 
    "getCache", 
    "getGeometryData", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### Account.MapsTraining._MapsTraining__getResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress, vehType, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.MapsTraining"
}

**Additional Topics:** Battle Modes and Scenarios

### Account.MapsTraining._MapsTraining__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.MapsTraining"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication

### Account.MapsTraining.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.MapsTraining"
}

**Additional Topics:** Battle Modes and Scenarios

### Account.MapsTraining.getGeometryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, geometryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.MapsTraining"
}

**Additional Topics:** Battle Modes and Scenarios

### Account.MapsTraining.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.MapsTraining"
}

**Additional Topics:** Battle Modes and Scenarios

### Account.MapsTraining.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.MapsTraining"
}

**Additional Topics:** Battle Modes and Scenarios

### Account.MapsTraining.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.MapsTraining"
}

**Additional Topics:** Battle Modes and Scenarios

### Account.MapsTraining.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.MapsTraining"
}

**Additional Topics:** Client-Server Communication, Battle Modes and Scenarios

### Account.NotificationItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_NotificationItem__compare"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### Account.NotificationItem._NotificationItem__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.NotificationItem"
}

**Additional Topics:** Social Features and Communication

### Account.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic

### Account.PlayerAccount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 173, 
  "attribute_names": [
    "_PlayerAccount__cancelCommands", 
    "_PlayerAccount__doCmd", 
    "_PlayerAccount__getRequestID", 
    "_PlayerAccount__onStreamCompletePredef", 
    "_doCmdInt", 
    "_doCmdInt2", 
    "_doCmdInt2Str", 
    "_doCmdInt3", 
    "_doCmdInt3Str", 
    "_doCmdInt4", 
    "_doCmdIntArr", 
    "_doCmdIntArrStrArr", 
    "_doCmdIntStr", 
    "_doCmdIntStrArr", 
    "_doCmdNoArgs", 
    "_doCmdStr", 
    "_doCmdStrArr", 
    "_initTimeCorrection", 
    "_prbEntity", 
    "_subscribeForStream", 
    "_synchronizeCacheDict", 
    "_synchronizeCacheSimpleValue", 
    "_synchronizeDisabledPersonalMissions", 
    "_synchronizeEventNotifications", 
    "_synchronizeServerSettings", 
    "_update", 
    "activateClanBooster", 
    "activateGoodie", 
    "activatePersonalMissionsSeason", 
    "addBlueprintFragment", 
    "addCrewBooks", 
    "addEquipment", 
    "banUnbanUser", 
    "changeEventEnqueueData", 
    "connectionMgr", 
    "createArenaFromQueue", 
    "deactivateClanBoosters", 
    "dequeueEventBattles", 
    "dequeueMapbox", 
    "dequeueMapsTraininig", 
    "dequeueRandom", 
    "dequeueRanked", 
    "dequeueWinback", 
    "dismountEnhancement", 
    "doActions", 
    "enqueueEventBattles", 
    "enqueueMapbox", 
    "enqueueMapsTraininig", 
    "enqueueRandom", 
    "enqueueRanked", 
    "enqueueWinback", 
    "exchangeBlueprintsSale", 
    "flushArenaRelations", 
    "getPersonalMissionReward", 
    "getPersonalMissionsQuestRewards", 
    "getServerSettings", 
    "getUnpackedEventsData", 
    "handleKeyEvent", 
    "hangarSpace", 
    "isInBattleQueue", 
    "lobbyContext", 
    "logUXEvents", 
    "logXMPPEvents", 
    "makeDenunciation", 
    "messenger_onActionByServer_chat2", 
    "objectsSelectionEnabled", 
    "onArenaCreated", 
    "onArenaJoinFailure", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCenterIsLongDisconnected", 
    "onClanInfoReceived", 
    "onCmdResponse", 
    "onCmdResponseExt", 
    "onDequeued", 
    "onEnqueueFailure", 
    "onEnqueued", 
    "onGlobalMapReply", 
    "onGlobalMapUpdate", 
    "onIGRTypeChanged", 
    "onKickedFromArena", 
    "onKickedFromPrebattle", 
    "onKickedFromQueue", 
    "onKickedFromServer", 
    "onPrebattleJoinFailure", 
    "onPrebattleJoined", 
    "onPrebattleLeft", 
    "onSendPrebattleInvites", 
    "onStreamComplete", 
    "onTokenReceived", 
    "onUnitBrowserError", 
    "onUnitBrowserResultsSet", 
    "onUnitBrowserResultsUpdate", 
    "onUnitCallOk", 
    "onUnitError", 
    "onUnitNotify", 
    "onUnitUpdate", 
    "pausePersonalMissions", 
    "pawnFreeAwardList", 
    "prb_acceptInvite", 
    "prb_assign", 
    "prb_assignGroup", 
    "prb_changeArena", 
    "prb_changeArenaVoip", 
    "prb_changeComment", 
    "prb_changeGameplaysMask", 
    "prb_changeOpenStatus", 
    "prb_changeRoundLength", 
    "prb_createDev", 
    "prb_createTraining", 
    "prb_declineInvite", 
    "prb_join", 
    "prb_kick", 
    "prb_leave", 
    "prb_notReady", 
    "prb_ready", 
    "prb_sendInvites", 
    "prb_swapGroupsWithinTeam", 
    "prb_swapTeams", 
    "prb_swapTeamsWithinGroup", 
    "prb_teamNotReady", 
    "prb_teamReady", 
    "processInvitations", 
    "receiveActiveArenas", 
    "receiveConversionResults", 
    "receiveMultipleOfferGifts", 
    "receiveNotification", 
    "receiveOfferGift", 
    "receivePrebattleRoster", 
    "receivePrebattles", 
    "receiveQueueInfo", 
    "receiveServerStats", 
    "registerWithPlayerSatisfactionMgr", 
    "reloadShop", 
    "removeEquipment", 
    "removeGoodie", 
    "requestAccountDossier", 
    "requestMapsTrainingInitialConfiguration", 
    "requestPlayerClanInfo", 
    "requestPlayerGlobalRating", 
    "requestPlayerInfo", 
    "requestPlayersGlobalRating", 
    "requestPrebattleRoster", 
    "requestPrebattles", 
    "requestPrebattlesByName", 
    "requestQueueInfo", 
    "requestServerStats", 
    "requestSingleToken", 
    "requestToken", 
    "requestVehicleDossier", 
    "requestWGMBalanceInfo", 
    "resetPersonalMissions", 
    "resyncDossiers", 
    "runQuest", 
    "selectPersonalMissions", 
    "sendNotificationReply", 
    "setEnhancement", 
    "setLanguage", 
    "setOfferBannerSeen", 
    "setServiceRecordCustomizations", 
    "showGUI", 
    "startWatchingReplay", 
    "submitPlayerSatisfactionRating", 
    "targetBlur", 
    "targetFocus", 
    "unlockPostProgressionTree", 
    "update", 
    "updatePrebattle", 
    "verifyFinPassword"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "ClientChat.ClientChat"
  ]
}

### Account.PlayerAccount._PlayerAccount__cancelCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._PlayerAccount__doCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doCmdMethod, cmd, callback, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._PlayerAccount__getRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.PlayerAccount._doCmdInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int_, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdInt2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdInt2Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdInt3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdInt3Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdInt4

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, int4, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdIntArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, arr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdIntArrStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, intArr, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdIntStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdIntStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdNoArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._initTimeCorrection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### Account.PlayerAccount._subscribeForStream

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Events and Handlers

### Account.PlayerAccount._synchronizeCacheDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repDict, diffDict, key, syncMode, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication

### Account.PlayerAccount._synchronizeCacheSimpleValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountPropName, diffDict, key, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication

### Account.PlayerAccount._synchronizeDisabledPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diffDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.PlayerAccount._synchronizeEventNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### Account.PlayerAccount._synchronizeServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diffDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication

### Account.PlayerAccount._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerEvents, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.activateClanBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterId, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Clans and Team Play

### Account.PlayerAccount.activateGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Store and Purchases

### Account.PlayerAccount.activatePersonalMissionsSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branches, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Missions and Objectives

### Account.PlayerAccount.addBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.addCrewBooks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Crew and Skills

### Account.PlayerAccount.addEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.banUnbanUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.changeEventEnqueueData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Events and Handlers, Matchmaker and Matchmaking

### Account.PlayerAccount.createArenaFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic, Matchmaker and Matchmaking

### Account.PlayerAccount.deactivateClanBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Clans and Team Play

### Account.PlayerAccount.dequeueEventBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Matchmaker and Matchmaking

### Account.PlayerAccount.dequeueMapbox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.dequeueMapsTraininig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.dequeueRandom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.dequeueRanked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Modes and Scenarios, Matchmaker and Matchmaking

### Account.PlayerAccount.dequeueWinback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.dismountEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID, slot, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.doActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doActionsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.enqueueEventBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Matchmaker and Matchmaking

### Account.PlayerAccount.enqueueMapbox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.enqueueMapsTraininig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapGeometryID, vehCompDescr, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.enqueueRandom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.enqueueRanked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Modes and Scenarios, Matchmaker and Matchmaking

### Account.PlayerAccount.enqueueWinback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.exchangeBlueprintsSale

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.flushArenaRelations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.getPersonalMissionReward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Missions and Objectives, Progression and Economy

### Account.PlayerAccount.getPersonalMissionsQuestRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Missions and Objectives

### Account.PlayerAccount.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### Account.PlayerAccount.getUnpackedEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Events and Handlers

### Account.PlayerAccount.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Events and Handlers, Controls and Input

### Account.PlayerAccount.isInBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic, Matchmaker and Matchmaking

### Account.PlayerAccount.logUXEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Events and Handlers

### Account.PlayerAccount.logXMPPEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intArr, strArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Events and Handlers

### Account.PlayerAccount.makeDenunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, violatorKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.messenger_onActionByServer_chat2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### Account.PlayerAccount.objectsSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onArenaCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onCenterIsLongDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLongDisconnected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onClanInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDBID, clanName, clanAbbrev, clanMotto, clanDescription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Clans and Team Play

### Account.PlayerAccount.onCmdResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication

### Account.PlayerAccount.onCmdResponseExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr, ext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication

### Account.PlayerAccount.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.onEnqueueFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.onGlobalMapReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onGlobalMapUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onIGRTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reasonCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.onKickedFromPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reasonCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.onKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication

### Account.PlayerAccount.onPrebattleJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.onPrebattleJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.onPrebattleLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.onSendPrebattleInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, name, clanDBID, clanAbbrev, prebattleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### Account.PlayerAccount.onStreamComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, streamID, desc, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onUnitBrowserError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onUnitBrowserResultsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onUnitBrowserResultsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onUnitCallOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication

### Account.PlayerAccount.onUnitError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onUnitNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Events and Handlers

### Account.PlayerAccount.onUnitUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.pausePersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, personalMissionsIDs, questType, enable, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Missions and Objectives

### Account.PlayerAccount.pawnFreeAwardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questType, questID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_acceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Social Features and Communication

### Account.PlayerAccount.prb_assign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, roster, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_assignGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, roster, group, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_changeArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.prb_changeArenaVoip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVoipChannels, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.prb_changeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comment, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_changeGameplaysMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameplaysMask, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_changeOpenStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOpened, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_changeRoundLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roundLength, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_createDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_createTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Modes and Scenarios

### Account.PlayerAccount.prb_declineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Social Features and Communication

### Account.PlayerAccount.prb_join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID, clusterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_kick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_notReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_ready

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_sendInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Social Features and Communication

### Account.PlayerAccount.prb_swapGroupsWithinTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, groupA, groupB, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_swapTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_swapTeamsWithinGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_teamNotReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_teamReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, force, gameplaysMask, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.processInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invitations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Platform and System Integration

### Account.PlayerAccount.receiveActiveArenas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenas)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.receiveConversionResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.receiveMultipleOfferGifts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Store and Purchases

### Account.PlayerAccount.receiveNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Social Features and Communication

### Account.PlayerAccount.receiveOfferGift

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Store and Purchases

### Account.PlayerAccount.receivePrebattleRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic, Matchmaker and Matchmaking

### Account.PlayerAccount.receivePrebattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.receiveQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.PlayerAccount.receiveServerStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication

### Account.PlayerAccount.registerWithPlayerSatisfactionMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.reloadShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Store and Purchases

### Account.PlayerAccount.removeEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.removeGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID, count, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Store and Purchases

### Account.PlayerAccount.requestAccountDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.PlayerAccount.requestMapsTrainingInitialConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Missions and Objectives

### Account.PlayerAccount.requestPlayerClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Missions and Objectives

### Account.PlayerAccount.requestPlayerGlobalRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.PlayerAccount.requestPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.PlayerAccount.requestPlayersGlobalRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.PlayerAccount.requestPrebattleRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Matchmaker and Matchmaking, Missions and Objectives

### Account.PlayerAccount.requestPrebattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType, sort_key, idle, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### Account.PlayerAccount.requestPrebattlesByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType, idle, creatorMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### Account.PlayerAccount.requestQueueInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Missions and Objectives

### Account.PlayerAccount.requestServerStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.PlayerAccount.requestSingleToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.PlayerAccount.requestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.PlayerAccount.requestVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehTypeCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### Account.PlayerAccount.requestWGMBalanceInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### Account.PlayerAccount.resetPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, personalMissionsIDs, questType, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Missions and Objectives

### Account.PlayerAccount.resyncDossiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullResync)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Client-Server Communication

### Account.PlayerAccount.runQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questType, questIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Missions and Objectives

### Account.PlayerAccount.selectPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, personalMissionsIDs, questType, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Missions and Objectives

### Account.PlayerAccount.sendNotificationReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificationID, purge, actionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Social Features and Communication

### Account.PlayerAccount.setEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID, slot, enhancementID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.setLanguage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, language)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Localization and Text

### Account.PlayerAccount.setOfferBannerSeen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Store and Purchases

### Account.PlayerAccount.setServiceRecordCustomizations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### Account.PlayerAccount.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.startWatchingReplay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Replays and Battle Recording

### Account.PlayerAccount.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.targetBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.targetFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.unlockPostProgressionTree

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Progression and Economy

### Account.PlayerAccount.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.updatePrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

**Additional Topics:** Battle Logic

### Account.PlayerAccount.verifyFinPassword

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, finPassword, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.PlayerAccount"
}

### Account.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.SPAFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCountry", 
    "getFlag", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.SPAFlags.getCountry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SPAFlags"
}

### Account.SPAFlags.getFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SPAFlags"
}

### Account.SPAFlags.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SPAFlags"
}

### Account.SPAFlags.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SPAFlags"
}

### Account.SPAFlags.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SPAFlags"
}

### Account.SPAFlags.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SPAFlags"
}

**Additional Topics:** Client-Server Communication

### Account.SessionStatistics

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SessionStatistics__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetStats", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### Account.SessionStatistics._SessionStatistics__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SessionStatistics"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication

### Account.SessionStatistics.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SessionStatistics"
}

**Additional Topics:** Statistics and Analytics

### Account.SessionStatistics.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SessionStatistics"
}

**Additional Topics:** Statistics and Analytics

### Account.SessionStatistics.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SessionStatistics"
}

**Additional Topics:** Statistics and Analytics

### Account.SessionStatistics.resetStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SessionStatistics"
}

**Additional Topics:** Statistics and Analytics

### Account.SessionStatistics.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SessionStatistics"
}

**Additional Topics:** Statistics and Analytics

### Account.SessionStatistics.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.SessionStatistics"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication

### Account.TelecomRentals

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_lobbyContext", 
    "_onCmdResponseReceived", 
    "getAvailableRentCount", 
    "getRentsPending", 
    "getRosterExpirationTime", 
    "getTotalRentCount", 
    "hasPartnership", 
    "isActive", 
    "isBlocked", 
    "itemsCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetRentsPending", 
    "setAccount", 
    "setRentPending", 
    "setRentalTokensDev", 
    "simulateRentTank", 
    "synchronize", 
    "togglePartnership"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.TelecomRentals._onCmdResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

**Additional Topics:** Client-Server Communication

### Account.TelecomRentals.getAvailableRentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.getRentsPending

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.getRosterExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

**Additional Topics:** Matchmaker and Matchmaking

### Account.TelecomRentals.getTotalRentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.hasPartnership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.isBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.resetRentsPending

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.setRentPending

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.setRentalTokensDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.simulateRentTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

**Additional Topics:** Vehicles

### Account.TelecomRentals.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

**Additional Topics:** Client-Server Communication

### Account.TelecomRentals.togglePartnership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partnershipState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.TelecomRentals"
}

### Account._AccountRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fileServerSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account._AccountRepository.fileServerSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account._AccountRepository"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### Account._isIntList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (l)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Account._isList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Account._isStrList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (l)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Account._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### Account.g_accountRepository

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    {
      "name": "shop", 
      "type": "account_helpers.Shop.Shop"
    }, 
    {
      "name": "eventsData", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "goodies", 
      "type": "account_helpers.ClientGoodies.ClientGoodies"
    }, 
    {
      "name": "tradeIn", 
      "type": "account_helpers.trade_in.TradeIn"
    }, 
    {
      "name": "vehicleRotation", 
      "type": "account_helpers.vehicle_rotation.VehicleRotation"
    }, 
    {
      "name": "challenges", 
      "type": "account_helpers.challenges.Challenges"
    }, 
    {
      "name": "battlePass", 
      "type": "account_helpers.battle_pass.BattlePassManager"
    }, 
    {
      "name": "requestID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "renewableSubscription", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "contactInfo", 
      "type": "ContactInfo.ContactInfo"
    }, 
    {
      "name": "badges", 
      "type": "account_helpers.client_badges.ClientBadges"
    }, 
    {
      "name": "className", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "questProgress", 
      "type": "account_helpers.QuestProgress.QuestProgress"
    }, 
    {
      "name": "dossierCache", 
      "type": "account_helpers.DossierCache.DossierCache"
    }, 
    {
      "name": "stats", 
      "type": "account_helpers.Stats.Stats"
    }, 
    {
      "name": "gameRestrictions", 
      "type": "account_helpers.game_restrictions.GameRestrictions"
    }, 
    {
      "name": "petSystem", 
      "type": "account_helpers.pet_system.PetSystem"
    }, 
    {
      "name": "serverSettings", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "offers", 
      "type": "account_helpers.offers.sync_data.OffersSyncData"
    }, 
    {
      "name": "inventory", 
      "type": "account_helpers.Inventory.Inventory"
    }, 
    {
      "name": "dogTags", 
      "type": "account_helpers.dog_tags.DogTags"
    }, 
    {
      "name": "winback", 
      "type": "account_helpers.winback.Winback"
    }, 
    {
      "name": "commandProxy", 
      "type": "Account._ClientCommandProxy"
    }, 
    {
      "name": "achievements20", 
      "type": "account_helpers.achievements20.Achievements20"
    }, 
    {
      "name": "prebattleAutoInvites", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "prebattleInvites", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "prebattleInvitations", 
      "type": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
    }, 
    {
      "name": "intUserSettings", 
      "type": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
    }, 
    {
      "name": "spaFlags", 
      "type": "account_helpers.spa_flags.SPAFlags"
    }, 
    {
      "name": "crewAccountController", 
      "type": "account_helpers.CrewAccountController.CrewAccountController"
    }, 
    {
      "name": "customFilesCache", 
      "type": "account_helpers.CustomFilesCache.CustomFilesCache"
    }, 
    {
      "name": "ranked", 
      "type": "account_helpers.client_ranked.ClientRanked"
    }, 
    {
      "name": "blueprints", 
      "type": "account_helpers.client_blueprints.ClientBlueprints"
    }, 
    {
      "name": "recycleBin", 
      "type": "account_helpers.client_recycle_bin.ClientRecycleBin"
    }, 
    {
      "name": "epicMetaGame", 
      "type": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
    }, 
    {
      "name": "anonymizer", 
      "type": "account_helpers.client_anonymizer.ClientAnonymizer"
    }, 
    {
      "name": "telecomRentals", 
      "type": "account_helpers.telecom_rentals.TelecomRentals"
    }, 
    {
      "name": "personalMissionsLock", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "eventNotifications", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "mapsTraining", 
      "type": "account_helpers.maps_training.MapsTraining"
    }, 
    {
      "name": "syncData", 
      "type": "account_helpers.AccountSyncData.AccountSyncData"
    }, 
    {
      "name": "giftSystem", 
      "type": "account_helpers.gift_system.GiftSystem"
    }, 
    {
      "name": "battleResultsCache", 
      "type": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
    }, 
    {
      "name": "gMap", 
      "type": "__builtin__.instance"
    }, 
    {
      "name": "battleRoyale", 
      "type": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
    }, 
    {
      "name": "festivities", 
      "type": "account_helpers.festivity_manager.FestivityManager"
    }, 
    {
      "name": "weeklyQuests", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "freePremiumCrew", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "clanMembers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "platformBlueprintsConvertSaleLimits", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "dailyQuests", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "Account._AccountRepository"
}

### Account.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Clans and Team Play

### Account.getSchemaManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Account.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### Account.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.long"
}

### Account.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Account.long"
}

### Account.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Account.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components

### Account.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- Account - **IMPORTS** -> account_helpers.settings_core.IntUserSettings (Runtime module namespace reference)
- Account - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- Account - **IMPORTS** -> account_helpers.client_ranked (Runtime module namespace reference)
- Account.BattlePassManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.BattlePassManager - **DECLARES_METHOD** -> Account.BattlePassManager.activateChapter (Runtime class dictionary)
- Account.BattlePassManager - **DECLARES_METHOD** -> Account.BattlePassManager.synchronize (Runtime class dictionary)
- Account.BattlePassManager - **DECLARES_METHOD** -> Account.BattlePassManager.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.BattlePassManager - **DECLARES_METHOD** -> Account.BattlePassManager.onAccountBecomePlayer (Runtime class dictionary)
- Account.BattlePassManager - **DECLARES_METHOD** -> Account.BattlePassManager.getCache (Runtime class dictionary)
- Account.BattlePassManager - **DECLARES_METHOD** -> Account.BattlePassManager._BattlePassManager__onGetCacheResponse (Runtime class dictionary)
- Account.SessionStatistics - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.SessionStatistics - **DECLARES_METHOD** -> Account.SessionStatistics.resetStats (Runtime class dictionary)
- Account.SessionStatistics - **DECLARES_METHOD** -> Account.SessionStatistics.setAccount (Runtime class dictionary)
- Account.SessionStatistics - **DECLARES_METHOD** -> Account.SessionStatistics.synchronize (Runtime class dictionary)
- Account.SessionStatistics - **DECLARES_METHOD** -> Account.SessionStatistics.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.SessionStatistics - **DECLARES_METHOD** -> Account.SessionStatistics.onAccountBecomePlayer (Runtime class dictionary)
- Account.SessionStatistics - **DECLARES_METHOD** -> Account.SessionStatistics.getCache (Runtime class dictionary)
- Account.SessionStatistics - **DECLARES_METHOD** -> Account.SessionStatistics._SessionStatistics__onGetCacheResponse (Runtime class dictionary)
- Account.SPAFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.SPAFlags - **DECLARES_METHOD** -> Account.SPAFlags.getFlag (Runtime class dictionary)
- Account.SPAFlags - **DECLARES_METHOD** -> Account.SPAFlags.setAccount (Runtime class dictionary)
- Account.SPAFlags - **DECLARES_METHOD** -> Account.SPAFlags.getCountry (Runtime class dictionary)
- Account.SPAFlags - **DECLARES_METHOD** -> Account.SPAFlags.synchronize (Runtime class dictionary)
- Account.SPAFlags - **DECLARES_METHOD** -> Account.SPAFlags.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.SPAFlags - **DECLARES_METHOD** -> Account.SPAFlags.onAccountBecomePlayer (Runtime class dictionary)
- Account.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.long - **DECLARES_METHOD** -> Account.long.conjugate (Runtime class dictionary)
- Account.long - **DECLARES_METHOD** -> Account.long.bit_length (Runtime class dictionary)
- Account - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- Account - **IMPORTS** -> account_helpers.CustomFilesCache (Runtime module namespace reference)
- Account - **IMPORTS** -> typing (Runtime module namespace reference)
- Account - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- Account - **IMPORTS** -> account_helpers.QuestProgress (Runtime module namespace reference)
- Account - **IMPORTS** -> account_helpers.DossierCache (Runtime module namespace reference)
- Account.GiftSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.GiftSystem - **DECLARES_METHOD** -> Account.GiftSystem.requestGiftsHistory (Runtime class dictionary)
- Account.GiftSystem - **DECLARES_METHOD** -> Account.GiftSystem.synchronize (Runtime class dictionary)
- Account.GiftSystem - **DECLARES_METHOD** -> Account.GiftSystem.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.GiftSystem - **DECLARES_METHOD** -> Account.GiftSystem.onAccountBecomePlayer (Runtime class dictionary)
- Account.GiftSystem - **DECLARES_METHOD** -> Account.GiftSystem._GiftSystem__onGetCacheResponse (Runtime class dictionary)
- Account.GiftSystem - **DECLARES_METHOD** -> Account.GiftSystem.getCache (Runtime class dictionary)
- Account - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- Account - **IMPORTS** -> shared_utils.account_helpers.BattleResultsCache (Runtime module namespace reference)
- Account - **IMPORTS** -> account_helpers.tokens (Runtime module namespace reference)
- Account.NotificationItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.NotificationItem - **DECLARES_METHOD** -> Account.NotificationItem._NotificationItem__compare (Runtime class dictionary)
- Account - **IMPORTS** -> account_helpers.client_badges (Runtime module namespace reference)
- Account.DogTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.unlockComponentsDev (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags._DogTags__handleSynchNotifications (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.isSynchronized (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.setAccount (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.updateSetting (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.setProgressDev (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.getDisplayableDT (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.onAccountBecomePlayer (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags._DogTags__onGetCacheResponse (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags._DogTags__handleResetNotifications (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.getCache (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.getUnlockedComps (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.getUnseenCustomizableComps (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.unlockAllComponentsDev (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.equipDT (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.getDisplayableDTForComponents (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.getDogTagComponentForAccount (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.updateSettings (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags._DogTags__onUpdatePlayerDTCmdResponseReceived (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.synchronize (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.updatePlayerDT (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.getUnseenComps (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.getSkillData (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.getComponentProgress (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags._makeDisplayableDT (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.getUnseenCoupledComps (Runtime class dictionary)
- Account.DogTags - **DECLARES_METHOD** -> Account.DogTags.lockComponentsDev (Runtime class dictionary)
- Account.PlayerAccount - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- Account.PlayerAccount - **INHERITS** -> ClientChat.ClientChat (Runtime class __bases__)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.enqueueRandom (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestVehicleDossier (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.activatePersonalMissionsSeason (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.sendNotificationReply (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.pausePersonalMissions (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_changeArena (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.resetPersonalMissions (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onKickedFromArena (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestMapsTrainingInitialConfiguration (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onPrebattleJoinFailure (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_sendInvites (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestQueueInfo (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_changeOpenStatus (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._subscribeForStream (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_createTraining (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdIntStr (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestToken (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestPlayerInfo (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_swapTeams (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onEnqueued (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.activateGoodie (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.messenger_onActionByServer_chat2 (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.selectPersonalMissions (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_changeRoundLength (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_createDev (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.receiveOfferGift (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestPrebattlesByName (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.exchangeBlueprintsSale (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.receiveConversionResults (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.targetBlur (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.setEnhancement (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.showGUI (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._PlayerAccount__cancelCommands (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.dequeueMapbox (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._PlayerAccount__doCmd (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_notReady (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdInt (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdIntArrStrArr (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._PlayerAccount__getRequestID (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.receiveNotification (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.processInvitations (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onUnitBrowserError (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.receivePrebattles (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onPrebattleLeft (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.logXMPPEvents (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_acceptInvite (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_assign (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.deactivateClanBoosters (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdStr (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestSingleToken (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_swapTeamsWithinGroup (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.enqueueWinback (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdInt2 (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestWGMBalanceInfo (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.runQuest (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onKickedFromServer (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestPrebattles (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_changeGameplaysMask (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.dequeueRandom (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.receiveServerStats (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.setServiceRecordCustomizations (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.removeGoodie (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdNoArgs (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onUnitBrowserResultsSet (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.doActions (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onBecomePlayer (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_leave (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._synchronizeEventNotifications (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.updatePrebattle (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.reloadShop (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestPrebattleRoster (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.enqueueMapsTraininig (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.enqueueEventBattles (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._synchronizeDisabledPersonalMissions (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestPlayerClanInfo (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.getUnpackedEventsData (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdInt3Str (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.submitPlayerSatisfactionRating (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.changeEventEnqueueData (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.startWatchingReplay (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.receivePrebattleRoster (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.receiveQueueInfo (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onUnitNotify (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.logUXEvents (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_teamNotReady (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._initTimeCorrection (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.objectsSelectionEnabled (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.handleKeyEvent (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._synchronizeServerSettings (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onPrebattleJoined (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdInt4 (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdInt3 (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdInt2Str (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_assignGroup (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.getPersonalMissionsQuestRewards (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.resyncDossiers (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.setOfferBannerSeen (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_teamReady (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onUnitBrowserResultsUpdate (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.dequeueRanked (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onUnitCallOk (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.verifyFinPassword (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onCmdResponse (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestServerStats (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onIGRTypeChanged (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_changeArenaVoip (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.targetFocus (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.isInBattleQueue (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.makeDenunciation (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onSendPrebattleInvites (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_changeComment (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestAccountDossier (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_join (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onArenaCreated (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.removeEquipment (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.receiveMultipleOfferGifts (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.unlockPostProgressionTree (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.dequeueWinback (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.receiveActiveArenas (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.activateClanBooster (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.addBlueprintFragment (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onDequeued (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._synchronizeCacheSimpleValue (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._update (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onGlobalMapUpdate (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.getPersonalMissionReward (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onTokenReceived (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onArenaJoinFailure (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onCmdResponseExt (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_declineInvite (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onClanInfoReceived (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_kick (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.enqueueRanked (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onUnitUpdate (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_swapGroupsWithinTeam (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdStrArr (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.dismountEnhancement (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestPlayersGlobalRating (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.dequeueMapsTraininig (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.flushArenaRelations (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onBecomeNonPlayer (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.setLanguage (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_PROPERTY** -> Account.PlayerAccount._prbEntity (Runtime property descriptor)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onKickedFromPrebattle (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.dequeueEventBattles (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.update (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.createArenaFromQueue (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onEnqueueFailure (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.addCrewBooks (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._synchronizeCacheDict (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.getServerSettings (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.prb_ready (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onStreamComplete (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onCenterIsLongDisconnected (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.pawnFreeAwardList (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdIntArr (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.requestPlayerGlobalRating (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.enqueueMapbox (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onUnitError (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.addEquipment (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.banUnbanUser (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount._doCmdIntStrArr (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onGlobalMapReply (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.onKickedFromQueue (Runtime class dictionary)
- Account.PlayerAccount - **DECLARES_METHOD** -> Account.PlayerAccount.registerWithPlayerSatisfactionMgr (Runtime class dictionary)
- Account - **IMPORTS** -> logging (Runtime module namespace reference)
- Account._AccountRepository - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account._AccountRepository - **DECLARES_PROPERTY** -> Account._AccountRepository.fileServerSettings (Runtime property descriptor)
- Account - **IMPORTS** -> copy (Runtime module namespace reference)
- Account.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.IConnectionManager - **DECLARES_METHOD** -> Account.IConnectionManager.initiateConnection (Runtime class dictionary)
- Account.IConnectionManager - **DECLARES_METHOD** -> Account.IConnectionManager.isConnected (Runtime class dictionary)
- Account.IConnectionManager - **DECLARES_PROPERTY** -> Account.IConnectionManager.serverUserName (Runtime property descriptor)
- Account.IConnectionManager - **DECLARES_METHOD** -> Account.IConnectionManager.setLastLogin (Runtime class dictionary)
- Account.IConnectionManager - **DECLARES_PROPERTY** -> Account.IConnectionManager.connectionMethod (Runtime property descriptor)
- Account.IConnectionManager - **DECLARES_METHOD** -> Account.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- Account.IConnectionManager - **DECLARES_PROPERTY** -> Account.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- Account.IConnectionManager - **DECLARES_PROPERTY** -> Account.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- Account.IConnectionManager - **DECLARES_METHOD** -> Account.IConnectionManager.isDisconnected (Runtime class dictionary)
- Account.IConnectionManager - **DECLARES_PROPERTY** -> Account.IConnectionManager.areaID (Runtime property descriptor)
- Account.IConnectionManager - **DECLARES_PROPERTY** -> Account.IConnectionManager.loginName (Runtime property descriptor)
- Account.IConnectionManager - **DECLARES_METHOD** -> Account.IConnectionManager.disconnect (Runtime class dictionary)
- Account.IConnectionManager - **DECLARES_METHOD** -> Account.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- Account.IConnectionManager - **DECLARES_PROPERTY** -> Account.IConnectionManager.url (Runtime property descriptor)
- Account.IConnectionManager - **DECLARES_METHOD** -> Account.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- Account.IConnectionManager - **DECLARES_PROPERTY** -> Account.IConnectionManager.lastLoginName (Runtime property descriptor)
- Account.IConnectionManager - **DECLARES_PROPERTY** -> Account.IConnectionManager.availableHosts (Runtime property descriptor)
- Account.IConnectionManager - **DECLARES_METHOD** -> Account.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- Account.IConnectionManager - **DECLARES_PROPERTY** -> Account.IConnectionManager.databaseID (Runtime property descriptor)
- Account.IConnectionManager - **DECLARES_METHOD** -> Account.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- Account.IConnectionManager - **DECLARES_PROPERTY** -> Account.IConnectionManager.peripheryID (Runtime property descriptor)
- Account.IConnectionManager - **DECLARES_METHOD** -> Account.IConnectionManager.isStandalone (Runtime class dictionary)
- Account - **IMPORTS** -> account_helpers.Shop (Runtime module namespace reference)
- Account - **IMPORTS** -> shared_utils.account_helpers.ClientInvitations (Runtime module namespace reference)
- Account - **IMPORTS** -> ClientPrebattle (Runtime module namespace reference)
- Account.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- Account - **IMPORTS** -> weakref (Runtime module namespace reference)
- Account.FestivityManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.FestivityManager - **DECLARES_METHOD** -> Account.FestivityManager.get (Runtime class dictionary)
- Account.FestivityManager - **DECLARES_METHOD** -> Account.FestivityManager._FestivityManager__onGetCacheResponse (Runtime class dictionary)
- Account.FestivityManager - **DECLARES_METHOD** -> Account.FestivityManager.synchronize (Runtime class dictionary)
- Account.FestivityManager - **DECLARES_METHOD** -> Account.FestivityManager.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.FestivityManager - **DECLARES_METHOD** -> Account.FestivityManager.onAccountBecomePlayer (Runtime class dictionary)
- Account.FestivityManager - **DECLARES_METHOD** -> Account.FestivityManager.getCache (Runtime class dictionary)
- Account.FestivityManager - **DECLARES_METHOD** -> Account.FestivityManager._FestivityManager__onGetResponse (Runtime class dictionary)
- Account - **EXPOSES_RUNTIME_INSTANCE** -> Account._AccountRepository (Instance found in module global namespace)
- Account - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- Account - **IMPORTS** -> Event (Runtime module namespace reference)
- Account.TelecomRentals - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.resetRentsPending (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals._onCmdResponseReceived (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.getRentsPending (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.setAccount (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.onAccountBecomePlayer (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.hasPartnership (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.simulateRentTank (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.getTotalRentCount (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.togglePartnership (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.setRentalTokensDev (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.isBlocked (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.getRosterExpirationTime (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.synchronize (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.isActive (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.setRentPending (Runtime class dictionary)
- Account.TelecomRentals - **DECLARES_METHOD** -> Account.TelecomRentals.getAvailableRentCount (Runtime class dictionary)
- Account - **IMPORTS** -> zlib (Runtime module namespace reference)
- Account - **IMPORTS** -> account_helpers.Stats (Runtime module namespace reference)
- Account - **IMPORTS** -> account_helpers.client_anonymizer (Runtime module namespace reference)
- Account.MapsTraining - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.MapsTraining - **DECLARES_METHOD** -> Account.MapsTraining._MapsTraining__onGetCacheResponse (Runtime class dictionary)
- Account.MapsTraining - **DECLARES_METHOD** -> Account.MapsTraining.setAccount (Runtime class dictionary)
- Account.MapsTraining - **DECLARES_METHOD** -> Account.MapsTraining.synchronize (Runtime class dictionary)
- Account.MapsTraining - **DECLARES_METHOD** -> Account.MapsTraining.getGeometryData (Runtime class dictionary)
- Account.MapsTraining - **DECLARES_METHOD** -> Account.MapsTraining.onAccountBecomePlayer (Runtime class dictionary)
- Account.MapsTraining - **DECLARES_METHOD** -> Account.MapsTraining.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.MapsTraining - **DECLARES_METHOD** -> Account.MapsTraining.getCache (Runtime class dictionary)
- Account.MapsTraining - **DECLARES_METHOD** -> Account.MapsTraining._MapsTraining__getResult (Runtime class dictionary)
- Account.Account - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- Account.Account - **INHERITS** -> ClientChat.ClientChat (Runtime class __bases__)
- Account.Account - **DECLARES_METHOD** -> Account.Account.enqueueRandom (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestVehicleDossier (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.activatePersonalMissionsSeason (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.sendNotificationReply (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.pausePersonalMissions (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_changeArena (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.resetPersonalMissions (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onKickedFromArena (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestMapsTrainingInitialConfiguration (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onPrebattleJoinFailure (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_sendInvites (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestQueueInfo (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_changeOpenStatus (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._subscribeForStream (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_createTraining (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdIntStr (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestToken (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestPlayerInfo (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_swapTeams (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onEnqueued (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.activateGoodie (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.messenger_onActionByServer_chat2 (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.selectPersonalMissions (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_changeRoundLength (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_createDev (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.receiveOfferGift (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestPrebattlesByName (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.exchangeBlueprintsSale (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.receiveConversionResults (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.targetBlur (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.setEnhancement (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.showGUI (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._PlayerAccount__cancelCommands (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.dequeueMapbox (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._PlayerAccount__doCmd (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_notReady (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdInt (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdIntArrStrArr (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._PlayerAccount__getRequestID (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.receiveNotification (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.processInvitations (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onUnitBrowserError (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.receivePrebattles (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onPrebattleLeft (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.logXMPPEvents (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_acceptInvite (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_assign (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.deactivateClanBoosters (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdStr (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestSingleToken (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_swapTeamsWithinGroup (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.enqueueWinback (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdInt2 (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestWGMBalanceInfo (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.runQuest (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onKickedFromServer (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestPrebattles (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_changeGameplaysMask (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.dequeueRandom (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.receiveServerStats (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.setServiceRecordCustomizations (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.removeGoodie (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdNoArgs (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onUnitBrowserResultsSet (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.doActions (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onBecomePlayer (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_leave (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._synchronizeEventNotifications (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.updatePrebattle (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.reloadShop (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestPrebattleRoster (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.enqueueMapsTraininig (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.enqueueEventBattles (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._synchronizeDisabledPersonalMissions (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestPlayerClanInfo (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.getUnpackedEventsData (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdInt3Str (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.submitPlayerSatisfactionRating (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.changeEventEnqueueData (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.startWatchingReplay (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.receivePrebattleRoster (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.receiveQueueInfo (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onUnitNotify (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.logUXEvents (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_teamNotReady (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._initTimeCorrection (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.objectsSelectionEnabled (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.handleKeyEvent (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._synchronizeServerSettings (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onPrebattleJoined (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdInt4 (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdInt3 (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdInt2Str (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_assignGroup (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.getPersonalMissionsQuestRewards (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.resyncDossiers (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.setOfferBannerSeen (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_teamReady (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onUnitBrowserResultsUpdate (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.dequeueRanked (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onUnitCallOk (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.verifyFinPassword (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onCmdResponse (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestServerStats (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onIGRTypeChanged (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_changeArenaVoip (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.targetFocus (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.isInBattleQueue (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.makeDenunciation (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onSendPrebattleInvites (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_changeComment (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestAccountDossier (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_join (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onArenaCreated (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.removeEquipment (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.receiveMultipleOfferGifts (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.unlockPostProgressionTree (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.dequeueWinback (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.receiveActiveArenas (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.activateClanBooster (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.addBlueprintFragment (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onDequeued (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._synchronizeCacheSimpleValue (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._update (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onGlobalMapUpdate (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.getPersonalMissionReward (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onTokenReceived (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onArenaJoinFailure (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onCmdResponseExt (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_declineInvite (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onClanInfoReceived (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_kick (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.enqueueRanked (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onUnitUpdate (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_swapGroupsWithinTeam (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdStrArr (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.dismountEnhancement (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestPlayersGlobalRating (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.dequeueMapsTraininig (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.flushArenaRelations (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onBecomeNonPlayer (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.setLanguage (Runtime class dictionary)
- Account.Account - **DECLARES_PROPERTY** -> Account.Account._prbEntity (Runtime property descriptor)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onKickedFromPrebattle (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.dequeueEventBattles (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.update (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.createArenaFromQueue (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onEnqueueFailure (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.addCrewBooks (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._synchronizeCacheDict (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.getServerSettings (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.prb_ready (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onStreamComplete (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onCenterIsLongDisconnected (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.pawnFreeAwardList (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdIntArr (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.requestPlayerGlobalRating (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.enqueueMapbox (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onUnitError (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.addEquipment (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.banUnbanUser (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account._doCmdIntStrArr (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onGlobalMapReply (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.onKickedFromQueue (Runtime class dictionary)
- Account.Account - **DECLARES_METHOD** -> Account.Account.registerWithPlayerSatisfactionMgr (Runtime class dictionary)
- Account - **IMPORTS** -> account_helpers.ClientBattleRoyale (Runtime module namespace reference)
- Account - **IMPORTS** -> account_helpers.Inventory (Runtime module namespace reference)
- Account - **IMPORTS** -> account_helpers.client_epic_meta_game (Runtime module namespace reference)
- Account.Winback - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.Winback - **DECLARES_METHOD** -> Account.Winback.turnOffBattles (Runtime class dictionary)
- Account.ClientUnitMgr - **INHERITS** -> AccountUnitAPI.UnitClientAPI (Runtime class __bases__)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr._ClientUnitMgr__getNextRequestID (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr.onUnitCallOk (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr.invite (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr.setAllRosterSlots (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr.doCustomUnitCmd (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr._doUnitCmd (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr._clearUnit (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr.onUnitNotify (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr.onUnitUpdate (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_PROPERTY** -> Account.ClientUnitMgr.unit (Runtime property descriptor)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr._callAPI (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr.join (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr.clear (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr._restore (Runtime class dictionary)
- Account.ClientUnitMgr - **DECLARES_METHOD** -> Account.ClientUnitMgr.onUnitError (Runtime class dictionary)
- Account.Achievements20 - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.Achievements20 - **DECLARES_METHOD** -> Account.Achievements20.setAccount (Runtime class dictionary)
- Account.Achievements20 - **DECLARES_METHOD** -> Account.Achievements20.synchronize (Runtime class dictionary)
- Account.Achievements20 - **DECLARES_METHOD** -> Account.Achievements20.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.Achievements20 - **DECLARES_METHOD** -> Account.Achievements20._Achievements20__onGetCacheResponse (Runtime class dictionary)
- Account.Achievements20 - **DECLARES_METHOD** -> Account.Achievements20.onAccountBecomePlayer (Runtime class dictionary)
- Account.Achievements20 - **DECLARES_METHOD** -> Account.Achievements20.getCache (Runtime class dictionary)
- Account.Achievements20 - **DECLARES_METHOD** -> Account.Achievements20.setAchievementsLayout (Runtime class dictionary)
- Account.ClientChat - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.requestLastSysMessages (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.getArchiveInvites (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.findChatChannels (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.setChatActionsCallbacks (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.leaveChat (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat._ClientChat__systemMessageTimeProcessor (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat._ClientChat__dataTimeProcessor (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.requestChatChannelMembers (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.createPrebattleInvite (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat._ClientChat__receiveStreamedData (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.requestSystemChatChannels (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.requestVOIPCredentials (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.requestFriendStatus (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.addIgnored (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.getActiveInvites (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.requestChatChannelMembersCount (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.sendChannelChatCommand (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.acceptPrebattleInvite (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.findUsers (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat._processChatError (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.rejectInvite (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.createPrivate (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.removeFriend (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat._ClientChat__baseChannelChatCommand (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.destroyChatChannel (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.onChatActionFailure (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.enterChat (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.onChatAction (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat._ClientChat__baseInviteCommand (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.createBarterInvite (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.subscribeChatAction (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.broadcast (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.removeIgnored (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.addFriend (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.createChatChannel (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.acquireRequestID (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat._ClientChat__onReceiveInvite (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat._ClientChat__baseChatCommand (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.logVivoxLogin (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat._ClientChat__getChatActionCallbacks (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.requestUsersRoster (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat._ClientChat__inviteDataTimeProcessor (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.getChannelInfoById (Runtime class dictionary)
- Account.ClientChat - **DECLARES_METHOD** -> Account.ClientChat.unsubscribeChatAction (Runtime class dictionary)
- Account - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- Account - **EXPOSES_RUNTIME_INSTANCE** -> OfflineMapCreator.OfflineMapCreator (Instance found in module global namespace)
- Account.GameRestrictions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.GameRestrictions - **DECLARES_METHOD** -> Account.GameRestrictions.synchronize (Runtime class dictionary)
- Account.GameRestrictions - **DECLARES_METHOD** -> Account.GameRestrictions.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.GameRestrictions - **DECLARES_METHOD** -> Account.GameRestrictions.onAccountBecomePlayer (Runtime class dictionary)
- Account.GameRestrictions - **DECLARES_METHOD** -> Account.GameRestrictions.getCache (Runtime class dictionary)
- Account.GameRestrictions - **DECLARES_METHOD** -> Account.GameRestrictions._GameRestrictions__onGetCacheResponse (Runtime class dictionary)
- Account.ClientUnitBrowser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.ClientUnitBrowser - **DECLARES_METHOD** -> Account.ClientUnitBrowser.right (Runtime class dictionary)
- Account.ClientUnitBrowser - **DECLARES_METHOD** -> Account.ClientUnitBrowser.onResultsSet (Runtime class dictionary)
- Account.ClientUnitBrowser - **DECLARES_METHOD** -> Account.ClientUnitBrowser.onError (Runtime class dictionary)
- Account.ClientUnitBrowser - **DECLARES_METHOD** -> Account.ClientUnitBrowser.clear (Runtime class dictionary)
- Account.ClientUnitBrowser - **DECLARES_METHOD** -> Account.ClientUnitBrowser.refresh (Runtime class dictionary)
- Account.ClientUnitBrowser - **DECLARES_METHOD** -> Account.ClientUnitBrowser.recenter (Runtime class dictionary)
- Account.ClientUnitBrowser - **DECLARES_METHOD** -> Account.ClientUnitBrowser.subscribe (Runtime class dictionary)
- Account.ClientUnitBrowser - **DECLARES_METHOD** -> Account.ClientUnitBrowser.unsubscribe (Runtime class dictionary)
- Account.ClientUnitBrowser - **DECLARES_METHOD** -> Account.ClientUnitBrowser.left (Runtime class dictionary)
- Account.ClientUnitBrowser - **DECLARES_METHOD** -> Account.ClientUnitBrowser.onResultsUpdate (Runtime class dictionary)
- Account - **IMPORTS** -> account_helpers.CrewAccountController (Runtime module namespace reference)
- Account.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.getAnchorParams (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_PROPERTY** -> Account.IHangarSpace.isModelLoaded (Runtime property descriptor)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.removeVehicle (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_PROPERTY** -> Account.IHangarSpace.visibilityMask (Runtime property descriptor)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_PROPERTY** -> Account.IHangarSpace.space (Runtime property descriptor)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.init (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.refreshSpace (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.destroy (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_PROPERTY** -> Account.IHangarSpace.isPremium (Runtime property descriptor)
- Account.IHangarSpace - **DECLARES_PROPERTY** -> Account.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- Account.IHangarSpace - **DECLARES_PROPERTY** -> Account.IHangarSpace.spaceInited (Runtime property descriptor)
- Account.IHangarSpace - **DECLARES_PROPERTY** -> Account.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_PROPERTY** -> Account.IHangarSpace.spaceID (Runtime property descriptor)
- Account.IHangarSpace - **DECLARES_PROPERTY** -> Account.IHangarSpace.spacePath (Runtime property descriptor)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.spaceLoading (Runtime class dictionary)
- Account.IHangarSpace - **DECLARES_PROPERTY** -> Account.IHangarSpace.inited (Runtime property descriptor)
- Account.IHangarSpace - **DECLARES_PROPERTY** -> Account.IHangarSpace.videoCameraController (Runtime property descriptor)
- Account.IHangarSpace - **DECLARES_METHOD** -> Account.IHangarSpace.updateVehicle (Runtime class dictionary)
- Account.EVENT_CLIENT_DATA - **DECLARES_METHOD** -> Account.EVENT_CLIENT_DATA.REVISION (Runtime class dictionary)
- Account - **IMPORTS** -> account_helpers.client_blueprints (Runtime module namespace reference)
- Account.ContactInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.ContactInfo - **DECLARES_METHOD** -> Account.ContactInfo.getLoginDataSection (Runtime class dictionary)
- Account.ContactInfo - **DECLARES_METHOD** -> Account.ContactInfo.readLocalLoginData (Runtime class dictionary)
- Account.ContactInfo - **DECLARES_METHOD** -> Account.ContactInfo.writeLocalLoginData (Runtime class dictionary)
- Account.ContactInfo - **DECLARES_METHOD** -> Account.ContactInfo._ContactInfo__checkLoginDataSection (Runtime class dictionary)
- Account - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- Account.PetSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.selectActiveBonus (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.addFirstClickSynergy (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.interactWithEvent (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.buyPet (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem._PetSystem__onGetCacheResponse (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.selectPetStateBehavior (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.onAccountBecomePlayer (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.getCache (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.selectPetName (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.addSynergyDev (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.synchronize (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.selectActivePet (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.addPetDev (Runtime class dictionary)
- Account.PetSystem - **DECLARES_METHOD** -> Account.PetSystem.activateEventDev (Runtime class dictionary)
- Account - **EXPOSES_RUNTIME_INSTANCE** -> ChatManager.ChatManager (Instance found in module global namespace)
- Account.OffersSyncData - **INHERITS** -> account_helpers.AccountSyncData.BaseSyncDataCache (Runtime class __bases__)
- Account.OffersSyncData - **DECLARES_METHOD** -> Account.OffersSyncData._synchronize (Runtime class dictionary)
- Account - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- Account - **IMPORTS** -> account_helpers.client_recycle_bin (Runtime module namespace reference)
- Account.AccountInputHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.AccountInputHandler - **DECLARES_METHOD** -> Account.AccountInputHandler.handleKeyEvent (Runtime class dictionary)
- Account.AccountInputHandler - **DECLARES_METHOD** -> Account.AccountInputHandler.handleAxisEvent (Runtime class dictionary)
- Account.AccountInputHandler - **DECLARES_METHOD** -> Account.AccountInputHandler.handleMouseEvent (Runtime class dictionary)
- Account - **IMPORTS** -> account_helpers.vehicle_rotation (Runtime module namespace reference)
- Account.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- Account - **IMPORTS** -> account_helpers.AccountSyncData (Runtime module namespace reference)
- Account.TradeIn - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.TradeIn - **DECLARES_METHOD** -> Account.TradeIn.addTokenDev (Runtime class dictionary)
- Account.TradeIn - **DECLARES_METHOD** -> Account.TradeIn._onCmdResponseReceived (Runtime class dictionary)
- Account.TradeIn - **DECLARES_METHOD** -> Account.TradeIn.removeTokenDev (Runtime class dictionary)
- Account.TradeIn - **DECLARES_METHOD** -> Account.TradeIn.setAccount (Runtime class dictionary)
- Account - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- Account.ClientGlobalMap - **INHERITS** -> GlobalMapBase.GlobalMapBase (Runtime class __bases__)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap._unpackBattleUnit (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap._removeBattleUnit (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap.clear (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap._ClientGlobalMap__callGlobalMapMethod (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap.onGlobalMapUpdate (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap.setAccount (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap._removeBattle (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap.subscribe (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap.unsubscribe (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap._unpackBattle (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap._ClientGlobalMap__getNextRequestID (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap.onGlobalMapReply (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap.joinBattle (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap.setDevMode (Runtime class dictionary)
- Account.ClientGlobalMap - **DECLARES_METHOD** -> Account.ClientGlobalMap.keepAlive (Runtime class dictionary)
- Account.StreamData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- Account.StreamData - **DECLARES_PROPERTY** -> Account.StreamData.origCrc32 (Runtime property descriptor)
- Account.StreamData - **DECLARES_METHOD** -> Account.StreamData._make (Runtime class dictionary)
- Account.StreamData - **DECLARES_PROPERTY** -> Account.StreamData.origPacketLen (Runtime property descriptor)
- Account.StreamData - **DECLARES_METHOD** -> Account.StreamData._asdict (Runtime class dictionary)
- Account.StreamData - **DECLARES_PROPERTY** -> Account.StreamData.crc32 (Runtime property descriptor)
- Account.StreamData - **DECLARES_PROPERTY** -> Account.StreamData.data (Runtime property descriptor)
- Account.StreamData - **DECLARES_METHOD** -> Account.StreamData._replace (Runtime class dictionary)
- Account.StreamData - **DECLARES_PROPERTY** -> Account.StreamData.packetLen (Runtime property descriptor)
- Account.StreamData - **DECLARES_PROPERTY** -> Account.StreamData.isCorrupted (Runtime property descriptor)
- Account.RangeStreamIDCallbacks - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.RangeStreamIDCallbacks - **DECLARES_METHOD** -> Account.RangeStreamIDCallbacks.addRangeCallback (Runtime class dictionary)
- Account.RangeStreamIDCallbacks - **DECLARES_METHOD** -> Account.RangeStreamIDCallbacks.delRangeCallback (Runtime class dictionary)
- Account.RangeStreamIDCallbacks - **DECLARES_METHOD** -> Account.RangeStreamIDCallbacks._RangeStreamIDCallbacks__getKeySequence (Runtime class dictionary)
- Account.RangeStreamIDCallbacks - **DECLARES_METHOD** -> Account.RangeStreamIDCallbacks.clear (Runtime class dictionary)
- Account.RangeStreamIDCallbacks - **DECLARES_METHOD** -> Account.RangeStreamIDCallbacks.getCallbackForStreamID (Runtime class dictionary)
- Account.Challenges - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges._Challenges__onGetCacheResponse (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.resetChallengeProgress (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.completeActiveQuest (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.onAccountBecomePlayer (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.surrenderChallenge (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.completeActiveChallenge (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.getCache (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.restartChallenge (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.failActiveQuest (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.setActiveChallengeAttempts (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.setChallengeCompletions (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.setChallengeRestartsUsed (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.synchronize (Runtime class dictionary)
- Account.Challenges - **DECLARES_METHOD** -> Account.Challenges.activateChallenge (Runtime class dictionary)
- Account - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- Account._ClientCommandProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account._ClientCommandProxy - **DECLARES_METHOD** -> Account._ClientCommandProxy.setGateway (Runtime class dictionary)
- Account._ClientCommandProxy - **DECLARES_METHOD** -> Account._ClientCommandProxy.perform (Runtime class dictionary)
- Account - **IMPORTS** -> account_helpers.ClientGoodies (Runtime module namespace reference)
- Account.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.getCredentials (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.getRegionCode (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.getServerSettings (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_PROPERTY** -> Account.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.isAccountComplete (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.getPeripheryName (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.setCredentials (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.update (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.setServerSettings (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.setAccountComplete (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.getBattlesCount (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.clear (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.getGuiCtx (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- Account.ILobbyContext - **DECLARES_PROPERTY** -> Account.ILobbyContext.collectUiStats (Runtime property descriptor)
- Account.ILobbyContext - **DECLARES_METHOD** -> Account.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)