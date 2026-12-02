# ReloadEffect

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/ReloadEffect
- **Objects:** 186
- **Updated:** 2026-12-02 10:57:02

## Objects

### ReloadEffect

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ReloadEffect.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "AutoReload", 
    "BARREL_DEBUG_ENABLED", 
    "BarrelReload", 
    "BigWorld", 
    "CallbackDelayer", 
    "ChargeableBurstReload", 
    "DualGunReload", 
    "ExtraShotClipReload", 
    "ExtraShotClipStates", 
    "GUN_RAMMER_EFFECT_NAME", 
    "GUN_RAMMER_TIME", 
    "IBattleSessionProvider", 
    "LOG_DEBUG", 
    "LoopSequence", 
    "ReloadEffectStrategy", 
    "ReloadEffectsType", 
    "STATIONARY_RELOAD_STATE", 
    "SimpleReload", 
    "SoundGroups", 
    "StationaryReload", 
    "TwinGunReload", 
    "_AutoReloadDesc", 
    "_BarrelReloadDesc", 
    "_CALIBER_RELOAD_SOUND_SWITCH", 
    "_ChargeableBurstReloadDesc", 
    "_DualGunReloadDesc", 
    "_ExtraShotClipReloadDesc", 
    "_GunReload", 
    "_ReloadDesc", 
    "_SimpleReloadDesc", 
    "_StationaryReloadDesc", 
    "_TwinGunReloadDesc", 
    "_createReloadEffectDesc", 
    "_logger", 
    "_needGunRammerEffect", 
    "_playGunRammerEffect", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "division", 
    "effectFromSection", 
    "fabs", 
    "gEffectsDisabled", 
    "isReplayPlayingWithTimeWarp", 
    "logging", 
    "playByInstance", 
    "playByName"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.AutoReload

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_AutoReload__onAlmostComplete", 
    "_AutoReload__onClipShellLoad", 
    "_AutoReload__onLoadComplete", 
    "_AutoReload__onShellInTheBarrel", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "ReloadEffect._GunReload"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.AutoReload._AutoReload__onAlmostComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.AutoReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.AutoReload._AutoReload__onClipShellLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.AutoReload"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ReloadEffect.AutoReload._AutoReload__onLoadComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.AutoReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.AutoReload._AutoReload__onShellInTheBarrel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellCount, reloadShellCount, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.AutoReload"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ReloadEffect.AutoReload.onClipLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.AutoReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.AutoReload.reloadEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.AutoReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.AutoReload.shotFail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.AutoReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.AutoReload.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.AutoReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.AutoReload.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.AutoReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.AutoReload.updateReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.AutoReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.BARREL_DEBUG_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### ReloadEffect.BarrelReload

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BarrelReload__playStartLongSound", 
    "_startOneShoot", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "ReloadEffect.SimpleReload"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.BarrelReload._BarrelReload__playStartLongSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.BarrelReload"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### ReloadEffect.BarrelReload._startOneShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invokeTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.BarrelReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.BarrelReload.onClipLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, shellsInClip, lastShell, canBeFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.BarrelReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.BarrelReload.reloadEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.BarrelReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.BarrelReload.shotFail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.BarrelReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.BarrelReload.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.BarrelReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.BarrelReload.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.BarrelReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.BarrelReload.updateReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.BarrelReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### ReloadEffect.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### ReloadEffect.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### ReloadEffect.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### ReloadEffect.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### ReloadEffect.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### ReloadEffect.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### ReloadEffect.ChargeableBurstReload

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ChargeableBurstReload__playDelayedBurstSounds", 
    "_ChargeableBurstReload__playDelayedReloadBetweenBurstSounds", 
    "_ChargeableBurstReload__playLastShellSound", 
    "_ChargeableBurstReload__playNextShellLoadedSound", 
    "_ChargeableBurstReload__playNextShellLoadingSound", 
    "_ChargeableBurstReload__playOneShellSound", 
    "_ChargeableBurstReload__stopCallbacks", 
    "_ChargeableBurstReload__updateBurstActive", 
    "_ChargeableBurstReload__updateBurstShoot", 
    "onAmmoStatesInfoUpdate", 
    "reloadEnd", 
    "start", 
    "stop"
  ], 
  "bases": [
    "ReloadEffect.SimpleReload"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playDelayedBurstSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Timers and Scheduling

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playDelayedReloadBetweenBurstSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Timers and Scheduling

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playLastShellSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Equipment and Consumables

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playNextShellLoadedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Equipment and Consumables

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playNextShellLoadingSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Equipment and Consumables

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playOneShellSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Equipment and Consumables

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__stopCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__updateBurstActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__updateBurstShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, burstShots, burstCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ChargeableBurstReload.onAmmoStatesInfoUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ChargeableBurstReload.reloadEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ChargeableBurstReload.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ChargeableBurstReload.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.DualGunReload

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_DualGunReload__onAmmoLow", 
    "_DualGunReload__onReloadStart", 
    "reloadEnd", 
    "start", 
    "stop", 
    "stopSoundEffect"
  ], 
  "bases": [
    "ReloadEffect._GunReload"
  ]
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect.DualGunReload._DualGunReload__onAmmoLow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.DualGunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect.DualGunReload._DualGunReload__onReloadStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.DualGunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect.DualGunReload.reloadEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.DualGunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect.DualGunReload.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.DualGunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect.DualGunReload.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.DualGunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect.DualGunReload.stopSoundEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.DualGunReload"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Turrets and Guns

### ReloadEffect.ExtraShotClipReload

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ExtraShotClipReload__playStartLongSound", 
    "_ExtraShotClipReload__reloadLongSound", 
    "_ExtraShotClipReload__startOneShoot", 
    "_calculateReloadFlags", 
    "reloadEnd", 
    "start", 
    "stop"
  ], 
  "bases": [
    "ReloadEffect.SimpleReload"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__playStartLongSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isClipFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__reloadLongSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alert, reloadShellCount, reloadStart, shellReloadTime, extraReloadState, isClipFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__startOneShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invokeTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ExtraShotClipReload._calculateReloadFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reloadInProgress, _, __, ___, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ExtraShotClipReload.reloadEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ExtraShotClipReload.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ExtraShotClipReload.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ExtraShotClipStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "EXTRA_FULL_RELOAD", 
    "FULL_RELOAD_WITH_EXTRA_TIME", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.GUN_RAMMER_EFFECT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cons_gun_rammer_start

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.GUN_RAMMER_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.IBattleSessionProvider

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

### ReloadEffect.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### ReloadEffect.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### ReloadEffect.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### ReloadEffect.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### ReloadEffect.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### ReloadEffect.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### ReloadEffect.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### ReloadEffect.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### ReloadEffect.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### ReloadEffect.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### ReloadEffect.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### ReloadEffect.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### ReloadEffect.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### ReloadEffect.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### ReloadEffect.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### ReloadEffect.LoopSequence

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LoopSequence__generateTimeLine", 
    "_LoopSequence__start", 
    "_LoopSequence__startCallback", 
    "isPlaying", 
    "schedule", 
    "stop"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.LoopSequence._LoopSequence__generateTimeLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loopStartDT, loopDuration, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.LoopSequence"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.LoopSequence._LoopSequence__start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.LoopSequence"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.LoopSequence._LoopSequence__startCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.LoopSequence"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ReloadEffect.LoopSequence.isPlaying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.LoopSequence"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.LoopSequence.schedule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reloadD, shellCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.LoopSequence"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### ReloadEffect.LoopSequence.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.LoopSequence"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ReloadEffectStrategy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ReloadEffectStrategy__currentReloadEffect", 
    "_ReloadEffectStrategy__gunReloadEffect", 
    "_ReloadEffectStrategy__intuitionReloadEffect", 
    "_ReloadEffectStrategy__reloadInProgress", 
    "_ReloadEffectStrategy__reloadStartEffect", 
    "_ReloadEffectStrategy__sessionProvider", 
    "getGunReloadType", 
    "getRelloadEffect", 
    "onAmmoStatesInfoUpdate", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ReloadEffectStrategy._ReloadEffectStrategy__reloadStartEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ReloadEffectStrategy.getGunReloadType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect.ReloadEffectStrategy.getRelloadEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ReloadEffectStrategy.onAmmoStatesInfoUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ReloadEffectStrategy.onClipLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, shellsInClip, lastShell, canBeFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ReloadEffectStrategy.reloadEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ReloadEffectStrategy.shotFail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ReloadEffectStrategy.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ReloadEffectStrategy.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ReloadEffectStrategy.updateReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.ReloadEffectsType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AUTO_RELOAD", 
    "BARREL_RELOAD", 
    "CHARGEABLEBURST_RELOAD", 
    "DUALGUN_RELOAD", 
    "EXTRASHOTCLIP_RELOAD", 
    "SIMPLE_RELOAD", 
    "STATIONARY_RELOAD", 
    "TWINGUN_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.STATIONARY_RELOAD_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "FINISHING", 
    "FIXING_GUN", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "TO_RELOADING_STATES", 
    "TRANSITION_STATES", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.STATIONARY_RELOAD_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.STATIONARY_RELOAD_STATE"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.SimpleReload

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SimpleReload__playSound", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "ReloadEffect._GunReload"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.SimpleReload._SimpleReload__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.SimpleReload"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### ReloadEffect.SimpleReload.onClipLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, shellsInClip, lastShell, canBeFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.SimpleReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.SimpleReload.reloadEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.SimpleReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.SimpleReload.shotFail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.SimpleReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.SimpleReload.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.SimpleReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.SimpleReload.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.SimpleReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.SimpleReload.updateReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.SimpleReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.StationaryReload

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_StationaryReload__playStartLongSound", 
    "_StationaryReload__sessionProvider", 
    "_calculateReloadFlags", 
    "_getStationaryReloadState", 
    "_startOneShoot", 
    "reloadEnd", 
    "start", 
    "stop"
  ], 
  "bases": [
    "ReloadEffect.SimpleReload"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.StationaryReload._StationaryReload__playStartLongSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.StationaryReload"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### ReloadEffect.StationaryReload._calculateReloadFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reloadInProgress, timeLeft, baseTime, clipCapacity, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.StationaryReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.StationaryReload._getStationaryReloadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.StationaryReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.StationaryReload._startOneShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invokeTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.StationaryReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.StationaryReload.reloadEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.StationaryReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.StationaryReload.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.StationaryReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.StationaryReload.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.StationaryReload"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.TwinGunReload

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_TwinGunReload__onReloadStart", 
    "reloadEnd", 
    "start", 
    "stop"
  ], 
  "bases": [
    "ReloadEffect._GunReload"
  ]
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect.TwinGunReload._TwinGunReload__onReloadStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.TwinGunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect.TwinGunReload.reloadEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.TwinGunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect.TwinGunReload.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.TwinGunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect.TwinGunReload.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect.TwinGunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._AutoReloadDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "almostComplete", 
    "almostCompleteT", 
    "ammoLow", 
    "autoLoaderFull", 
    "caliber", 
    "clipShellLoad", 
    "clipShellLoadT", 
    "create", 
    "createIntuitionReload", 
    "duration", 
    "effectType", 
    "lastShellAlert", 
    "reloadStart", 
    "shotFail", 
    "soundEvent"
  ], 
  "bases": [
    "ReloadEffect._ReloadDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._AutoReloadDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._AutoReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._AutoReloadDesc.createIntuitionReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._AutoReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._BarrelReloadDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ammoLow", 
    "caliber", 
    "create", 
    "createIntuitionReload", 
    "lastShellAlert", 
    "loopShell", 
    "loopShellLast", 
    "shellDt", 
    "shellDtLast", 
    "shellDuration", 
    "startLong", 
    "startLoop", 
    "stopLoop"
  ], 
  "bases": [
    "ReloadEffect._SimpleReloadDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._BarrelReloadDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._BarrelReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._BarrelReloadDesc.createIntuitionReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._BarrelReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._CALIBER_RELOAD_SOUND_SWITCH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

SWITCH_ext_rld_autoloader_caliber

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### ReloadEffect._ChargeableBurstReloadDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "burstLastShell", 
    "burstLastShellOffset", 
    "burstOneShell", 
    "burstOneShellOffset", 
    "burstReady", 
    "create", 
    "createIntuitionReload", 
    "nextBurstShellLoaded", 
    "nextBurstShellLoadedOffset", 
    "nextBurstShellLoading", 
    "nextBurstShellLoadingOffset"
  ], 
  "bases": [
    "ReloadEffect._SimpleReloadDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._ChargeableBurstReloadDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._ChargeableBurstReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._ChargeableBurstReloadDesc.createIntuitionReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._ChargeableBurstReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._DualGunReloadDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ammoLowSound", 
    "caliber", 
    "create", 
    "createIntuitionReload", 
    "runTimeDelta", 
    "runTimeDeltaAmmoLow"
  ], 
  "bases": [
    "ReloadEffect._SimpleReloadDesc"
  ]
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._DualGunReloadDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._DualGunReloadDesc"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._DualGunReloadDesc.createIntuitionReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._DualGunReloadDesc"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._ExtraShotClipReloadDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "create", 
    "extraShellCancel", 
    "extraShellDtLast", 
    "extraShellFinish", 
    "extraShellStart", 
    "extraShellStopUtility", 
    "extraShellduration"
  ], 
  "bases": [
    "ReloadEffect._BarrelReloadDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._ExtraShotClipReloadDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._ExtraShotClipReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._GunReload

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_calculateReloadFlags", 
    "_checkAndPlayGunRammerEffect", 
    "_desc", 
    "_stopGunRammerEffect", 
    "calculateReloadFlags", 
    "getEffectType", 
    "onAmmoStatesInfoUpdate", 
    "stopSoundEffect"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._GunReload._calculateReloadFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reloadInProgress, timeLeft, baseTime, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._GunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._GunReload._checkAndPlayGunRammerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reloadTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._GunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._GunReload._stopGunRammerEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._GunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._GunReload.calculateReloadFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reloadInProgress, timeLeft, baseTime, clipCapacity, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._GunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._GunReload.getEffectType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._GunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._GunReload.onAmmoStatesInfoUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._GunReload"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._GunReload.stopSoundEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._GunReload"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Turrets and Guns

### ReloadEffect._ReloadDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_intuitionOverrides", 
    "create", 
    "createIntuitionReload", 
    "hasUniqueIntuitionReload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._ReloadDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._ReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._ReloadDesc.createIntuitionReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._ReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._ReloadDesc.hasUniqueIntuitionReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._ReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._SimpleReloadDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "create", 
    "createIntuitionReload", 
    "duration", 
    "effectType", 
    "soundEvent"
  ], 
  "bases": [
    "ReloadEffect._ReloadDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._SimpleReloadDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._SimpleReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._SimpleReloadDesc.createIntuitionReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._SimpleReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._StationaryReloadDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "ReloadEffect._BarrelReloadDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._StationaryReloadDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._StationaryReloadDesc"
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._TwinGunReloadDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "caliber", 
    "create", 
    "createIntuitionReload", 
    "runTimeDeltaOneGun", 
    "runTimeDeltaTwinGun", 
    "twinGunSound"
  ], 
  "bases": [
    "ReloadEffect._SimpleReloadDesc"
  ]
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._TwinGunReloadDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._TwinGunReloadDesc"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._TwinGunReloadDesc.createIntuitionReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReloadEffect._TwinGunReloadDesc"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### ReloadEffect._createReloadEffectDesc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eType, dataSection, parentSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### ReloadEffect._needGunRammerEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect._playGunRammerEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.effectFromSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, parentSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ReloadEffect.fabs

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

fabs(x)

Return the absolute value of the float x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.gEffectsDisabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.isReplayPlayingWithTimeWarp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### ReloadEffect.playByInstance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundInstance)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ReloadEffect.playByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- ReloadEffect._GunReload - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- ReloadEffect._GunReload - **DECLARES_METHOD** -> ReloadEffect._GunReload.calculateReloadFlags (Runtime class dictionary)
- ReloadEffect._GunReload - **DECLARES_METHOD** -> ReloadEffect._GunReload._calculateReloadFlags (Runtime class dictionary)
- ReloadEffect._GunReload - **DECLARES_METHOD** -> ReloadEffect._GunReload.onAmmoStatesInfoUpdate (Runtime class dictionary)
- ReloadEffect._GunReload - **DECLARES_METHOD** -> ReloadEffect._GunReload.getEffectType (Runtime class dictionary)
- ReloadEffect._GunReload - **DECLARES_METHOD** -> ReloadEffect._GunReload._stopGunRammerEffect (Runtime class dictionary)
- ReloadEffect._GunReload - **DECLARES_METHOD** -> ReloadEffect._GunReload.stopSoundEffect (Runtime class dictionary)
- ReloadEffect._GunReload - **DECLARES_METHOD** -> ReloadEffect._GunReload._checkAndPlayGunRammerEffect (Runtime class dictionary)
- ReloadEffect.LoopSequence - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- ReloadEffect.LoopSequence - **DECLARES_METHOD** -> ReloadEffect.LoopSequence.schedule (Runtime class dictionary)
- ReloadEffect.LoopSequence - **DECLARES_METHOD** -> ReloadEffect.LoopSequence._LoopSequence__startCallback (Runtime class dictionary)
- ReloadEffect.LoopSequence - **DECLARES_METHOD** -> ReloadEffect.LoopSequence._LoopSequence__generateTimeLine (Runtime class dictionary)
- ReloadEffect.LoopSequence - **DECLARES_METHOD** -> ReloadEffect.LoopSequence.stop (Runtime class dictionary)
- ReloadEffect.LoopSequence - **DECLARES_METHOD** -> ReloadEffect.LoopSequence._LoopSequence__start (Runtime class dictionary)
- ReloadEffect.LoopSequence - **DECLARES_METHOD** -> ReloadEffect.LoopSequence.isPlaying (Runtime class dictionary)
- ReloadEffect._StationaryReloadDesc - **INHERITS** -> ReloadEffect._BarrelReloadDesc (Runtime class __bases__)
- ReloadEffect._StationaryReloadDesc - **DECLARES_METHOD** -> ReloadEffect._StationaryReloadDesc.create (Runtime class dictionary)
- ReloadEffect._SimpleReloadDesc - **INHERITS** -> ReloadEffect._ReloadDesc (Runtime class __bases__)
- ReloadEffect._SimpleReloadDesc - **DECLARES_METHOD** -> ReloadEffect._SimpleReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._SimpleReloadDesc - **DECLARES_METHOD** -> ReloadEffect._SimpleReloadDesc.create (Runtime class dictionary)
- ReloadEffect._TwinGunReloadDesc - **INHERITS** -> ReloadEffect._SimpleReloadDesc (Runtime class __bases__)
- ReloadEffect._TwinGunReloadDesc - **DECLARES_METHOD** -> ReloadEffect._TwinGunReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._TwinGunReloadDesc - **DECLARES_METHOD** -> ReloadEffect._TwinGunReloadDesc.create (Runtime class dictionary)
- ReloadEffect.ExtraShotClipStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ReloadEffect.TwinGunReload - **INHERITS** -> ReloadEffect._GunReload (Runtime class __bases__)
- ReloadEffect.TwinGunReload - **DECLARES_METHOD** -> ReloadEffect.TwinGunReload.start (Runtime class dictionary)
- ReloadEffect.TwinGunReload - **DECLARES_METHOD** -> ReloadEffect.TwinGunReload._TwinGunReload__onReloadStart (Runtime class dictionary)
- ReloadEffect.TwinGunReload - **DECLARES_METHOD** -> ReloadEffect.TwinGunReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.TwinGunReload - **DECLARES_METHOD** -> ReloadEffect.TwinGunReload.stop (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **INHERITS** -> ReloadEffect.SimpleReload (Runtime class __bases__)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playNextShellLoadedSound (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__stopCallbacks (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playDelayedBurstSounds (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload.stop (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload.onAmmoStatesInfoUpdate (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playDelayedReloadBetweenBurstSounds (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__updateBurstActive (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playNextShellLoadingSound (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playOneShellSound (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playLastShellSound (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__updateBurstShoot (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload - **DECLARES_METHOD** -> ReloadEffect.ChargeableBurstReload.start (Runtime class dictionary)
- ReloadEffect._BarrelReloadDesc - **INHERITS** -> ReloadEffect._SimpleReloadDesc (Runtime class __bases__)
- ReloadEffect._BarrelReloadDesc - **DECLARES_METHOD** -> ReloadEffect._BarrelReloadDesc.create (Runtime class dictionary)
- ReloadEffect._BarrelReloadDesc - **DECLARES_METHOD** -> ReloadEffect._BarrelReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect.DualGunReload - **INHERITS** -> ReloadEffect._GunReload (Runtime class __bases__)
- ReloadEffect.DualGunReload - **DECLARES_METHOD** -> ReloadEffect.DualGunReload._DualGunReload__onAmmoLow (Runtime class dictionary)
- ReloadEffect.DualGunReload - **DECLARES_METHOD** -> ReloadEffect.DualGunReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.DualGunReload - **DECLARES_METHOD** -> ReloadEffect.DualGunReload.stop (Runtime class dictionary)
- ReloadEffect.DualGunReload - **DECLARES_METHOD** -> ReloadEffect.DualGunReload.start (Runtime class dictionary)
- ReloadEffect.DualGunReload - **DECLARES_METHOD** -> ReloadEffect.DualGunReload._DualGunReload__onReloadStart (Runtime class dictionary)
- ReloadEffect.DualGunReload - **DECLARES_METHOD** -> ReloadEffect.DualGunReload.stopSoundEffect (Runtime class dictionary)
- ReloadEffect._AutoReloadDesc - **INHERITS** -> ReloadEffect._ReloadDesc (Runtime class __bases__)
- ReloadEffect._AutoReloadDesc - **DECLARES_METHOD** -> ReloadEffect._AutoReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._AutoReloadDesc - **DECLARES_METHOD** -> ReloadEffect._AutoReloadDesc.create (Runtime class dictionary)
- ReloadEffect.AutoReload - **INHERITS** -> ReloadEffect._GunReload (Runtime class __bases__)
- ReloadEffect.AutoReload - **DECLARES_METHOD** -> ReloadEffect.AutoReload._AutoReload__onLoadComplete (Runtime class dictionary)
- ReloadEffect.AutoReload - **DECLARES_METHOD** -> ReloadEffect.AutoReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.AutoReload - **DECLARES_METHOD** -> ReloadEffect.AutoReload.stop (Runtime class dictionary)
- ReloadEffect.AutoReload - **DECLARES_METHOD** -> ReloadEffect.AutoReload._AutoReload__onAlmostComplete (Runtime class dictionary)
- ReloadEffect.AutoReload - **DECLARES_METHOD** -> ReloadEffect.AutoReload.onClipLoad (Runtime class dictionary)
- ReloadEffect.AutoReload - **DECLARES_METHOD** -> ReloadEffect.AutoReload.start (Runtime class dictionary)
- ReloadEffect.AutoReload - **DECLARES_METHOD** -> ReloadEffect.AutoReload._AutoReload__onShellInTheBarrel (Runtime class dictionary)
- ReloadEffect.AutoReload - **DECLARES_METHOD** -> ReloadEffect.AutoReload.shotFail (Runtime class dictionary)
- ReloadEffect.AutoReload - **DECLARES_METHOD** -> ReloadEffect.AutoReload.updateReloadTime (Runtime class dictionary)
- ReloadEffect.AutoReload - **DECLARES_METHOD** -> ReloadEffect.AutoReload._AutoReload__onClipShellLoad (Runtime class dictionary)
- ReloadEffect - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- ReloadEffect._DualGunReloadDesc - **INHERITS** -> ReloadEffect._SimpleReloadDesc (Runtime class __bases__)
- ReloadEffect._DualGunReloadDesc - **DECLARES_METHOD** -> ReloadEffect._DualGunReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._DualGunReloadDesc - **DECLARES_METHOD** -> ReloadEffect._DualGunReloadDesc.create (Runtime class dictionary)
- ReloadEffect.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- ReloadEffect.CallbackDelayer - **DECLARES_METHOD** -> ReloadEffect.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- ReloadEffect.CallbackDelayer - **DECLARES_METHOD** -> ReloadEffect.CallbackDelayer.delayCallback (Runtime class dictionary)
- ReloadEffect.CallbackDelayer - **DECLARES_METHOD** -> ReloadEffect.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- ReloadEffect.CallbackDelayer - **DECLARES_METHOD** -> ReloadEffect.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- ReloadEffect.CallbackDelayer - **DECLARES_METHOD** -> ReloadEffect.CallbackDelayer.destroy (Runtime class dictionary)
- ReloadEffect.CallbackDelayer - **DECLARES_METHOD** -> ReloadEffect.CallbackDelayer.stopCallback (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> ReloadEffect.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> ReloadEffect.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> ReloadEffect.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.start (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.exit (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> ReloadEffect.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.stop (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> ReloadEffect.IBattleSessionProvider.shared (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> ReloadEffect.IBattleSessionProvider.invitations (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider - **DECLARES_METHOD** -> ReloadEffect.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ReloadEffect - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- ReloadEffect._ExtraShotClipReloadDesc - **INHERITS** -> ReloadEffect._BarrelReloadDesc (Runtime class __bases__)
- ReloadEffect._ExtraShotClipReloadDesc - **DECLARES_METHOD** -> ReloadEffect._ExtraShotClipReloadDesc.create (Runtime class dictionary)
- ReloadEffect.STATIONARY_RELOAD_STATE - **DECLARES_METHOD** -> ReloadEffect.STATIONARY_RELOAD_STATE.toString (Runtime class dictionary)
- ReloadEffect._ReloadDesc - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ReloadEffect._ReloadDesc - **DECLARES_METHOD** -> ReloadEffect._ReloadDesc.hasUniqueIntuitionReload (Runtime class dictionary)
- ReloadEffect._ReloadDesc - **DECLARES_METHOD** -> ReloadEffect._ReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._ReloadDesc - **DECLARES_METHOD** -> ReloadEffect._ReloadDesc.create (Runtime class dictionary)
- ReloadEffect.StationaryReload - **INHERITS** -> ReloadEffect.SimpleReload (Runtime class __bases__)
- ReloadEffect.StationaryReload - **DECLARES_METHOD** -> ReloadEffect.StationaryReload._getStationaryReloadState (Runtime class dictionary)
- ReloadEffect.StationaryReload - **DECLARES_METHOD** -> ReloadEffect.StationaryReload._calculateReloadFlags (Runtime class dictionary)
- ReloadEffect.StationaryReload - **DECLARES_METHOD** -> ReloadEffect.StationaryReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.StationaryReload - **DECLARES_METHOD** -> ReloadEffect.StationaryReload._StationaryReload__playStartLongSound (Runtime class dictionary)
- ReloadEffect.StationaryReload - **DECLARES_METHOD** -> ReloadEffect.StationaryReload.stop (Runtime class dictionary)
- ReloadEffect.StationaryReload - **DECLARES_METHOD** -> ReloadEffect.StationaryReload._startOneShoot (Runtime class dictionary)
- ReloadEffect.StationaryReload - **DECLARES_METHOD** -> ReloadEffect.StationaryReload.start (Runtime class dictionary)
- ReloadEffect - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- ReloadEffect.BarrelReload - **INHERITS** -> ReloadEffect.SimpleReload (Runtime class __bases__)
- ReloadEffect.BarrelReload - **DECLARES_METHOD** -> ReloadEffect.BarrelReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.BarrelReload - **DECLARES_METHOD** -> ReloadEffect.BarrelReload.stop (Runtime class dictionary)
- ReloadEffect.BarrelReload - **DECLARES_METHOD** -> ReloadEffect.BarrelReload._startOneShoot (Runtime class dictionary)
- ReloadEffect.BarrelReload - **DECLARES_METHOD** -> ReloadEffect.BarrelReload.onClipLoad (Runtime class dictionary)
- ReloadEffect.BarrelReload - **DECLARES_METHOD** -> ReloadEffect.BarrelReload.start (Runtime class dictionary)
- ReloadEffect.BarrelReload - **DECLARES_METHOD** -> ReloadEffect.BarrelReload._BarrelReload__playStartLongSound (Runtime class dictionary)
- ReloadEffect.BarrelReload - **DECLARES_METHOD** -> ReloadEffect.BarrelReload.shotFail (Runtime class dictionary)
- ReloadEffect.BarrelReload - **DECLARES_METHOD** -> ReloadEffect.BarrelReload.updateReloadTime (Runtime class dictionary)
- ReloadEffect - **IMPORTS** -> logging (Runtime module namespace reference)
- ReloadEffect.SimpleReload - **INHERITS** -> ReloadEffect._GunReload (Runtime class __bases__)
- ReloadEffect.SimpleReload - **DECLARES_METHOD** -> ReloadEffect.SimpleReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.SimpleReload - **DECLARES_METHOD** -> ReloadEffect.SimpleReload.stop (Runtime class dictionary)
- ReloadEffect.SimpleReload - **DECLARES_METHOD** -> ReloadEffect.SimpleReload.onClipLoad (Runtime class dictionary)
- ReloadEffect.SimpleReload - **DECLARES_METHOD** -> ReloadEffect.SimpleReload.start (Runtime class dictionary)
- ReloadEffect.SimpleReload - **DECLARES_METHOD** -> ReloadEffect.SimpleReload.shotFail (Runtime class dictionary)
- ReloadEffect.SimpleReload - **DECLARES_METHOD** -> ReloadEffect.SimpleReload._SimpleReload__playSound (Runtime class dictionary)
- ReloadEffect.SimpleReload - **DECLARES_METHOD** -> ReloadEffect.SimpleReload.updateReloadTime (Runtime class dictionary)
- ReloadEffect._ChargeableBurstReloadDesc - **INHERITS** -> ReloadEffect._SimpleReloadDesc (Runtime class __bases__)
- ReloadEffect._ChargeableBurstReloadDesc - **DECLARES_METHOD** -> ReloadEffect._ChargeableBurstReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._ChargeableBurstReloadDesc - **DECLARES_METHOD** -> ReloadEffect._ChargeableBurstReloadDesc.create (Runtime class dictionary)
- ReloadEffect - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- ReloadEffect.ReloadEffectStrategy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ReloadEffect.ReloadEffectStrategy - **DECLARES_METHOD** -> ReloadEffect.ReloadEffectStrategy.getGunReloadType (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy - **DECLARES_METHOD** -> ReloadEffect.ReloadEffectStrategy.getRelloadEffect (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy - **DECLARES_METHOD** -> ReloadEffect.ReloadEffectStrategy.reloadEnd (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy - **DECLARES_METHOD** -> ReloadEffect.ReloadEffectStrategy._ReloadEffectStrategy__reloadStartEffect (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy - **DECLARES_METHOD** -> ReloadEffect.ReloadEffectStrategy.stop (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy - **DECLARES_METHOD** -> ReloadEffect.ReloadEffectStrategy.onClipLoad (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy - **DECLARES_METHOD** -> ReloadEffect.ReloadEffectStrategy.start (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy - **DECLARES_METHOD** -> ReloadEffect.ReloadEffectStrategy.shotFail (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy - **DECLARES_METHOD** -> ReloadEffect.ReloadEffectStrategy.updateReloadTime (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy - **DECLARES_METHOD** -> ReloadEffect.ReloadEffectStrategy.onAmmoStatesInfoUpdate (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload - **INHERITS** -> ReloadEffect.SimpleReload (Runtime class __bases__)
- ReloadEffect.ExtraShotClipReload - **DECLARES_METHOD** -> ReloadEffect.ExtraShotClipReload._calculateReloadFlags (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload - **DECLARES_METHOD** -> ReloadEffect.ExtraShotClipReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload - **DECLARES_METHOD** -> ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__reloadLongSound (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload - **DECLARES_METHOD** -> ReloadEffect.ExtraShotClipReload.stop (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload - **DECLARES_METHOD** -> ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__startOneShoot (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload - **DECLARES_METHOD** -> ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__playStartLongSound (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload - **DECLARES_METHOD** -> ReloadEffect.ExtraShotClipReload.start (Runtime class dictionary)
- ReloadEffect.ReloadEffectsType - **INHERITS** -> __builtin__.object (Runtime class __bases__)