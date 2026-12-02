# Embedded file name: D:\Denis\wotres\wotres\wot_api_browser\wot_api_browser.py
from __future__ import print_function
import os
import sys
import re
import ast
import json
import time
import hashlib
import socket
import shutil
import zipfile
import tempfile
import threading
import multiprocessing
import traceback
import datetime
import xml.etree.ElementTree as ET
try:
    import Queue
except ImportError:
    import queue as Queue

try:
    import Tkinter as tk
    import ttk
    import tkFileDialog
    import tkMessageBox
except ImportError:
    import tkinter as tk
    from tkinter import ttk
    from tkinter import filedialog as tkFileDialog
    from tkinter import messagebox as tkMessageBox

try:
    import sqlite3
except ImportError:
    sqlite3 = None

import os
import json
import time
import hashlib
import shutil
import tempfile
import threading
import datetime
THEMATIC_THEMES = {'aiming': {'title': u'Aiming and Accuracy',
            'description': u'Aiming modes, gun convergence, dispersion, accuracy, and targeting.',
            'keywords': ['aim',
                         'aiming',
                         'crosshair',
                         'reticle',
                         'dispersion',
                         'accuracy',
                         'sniper',
                         'arcade',
                         'artillery',
                         'zoom',
                         'gunmarker',
                         'gun_marker',
                         'aimingmode'],
            'subthemes': {'reticle': u'Reticles',
                          'modes': u'Aiming Modes',
                          'accuracy': u'Accuracy and Dispersion',
                          'zoom': u'Zoom'}},
 'armor': {'title': u'Armor and Protection',
           'description': u'Armor models, armor zones, and vehicle protection.',
           'keywords': ['armor',
                        'armour',
                        'hullarmor',
                        'turretarmor',
                        'armorlayout',
                        'protection',
                        'effectivearmor'],
           'subthemes': {'hull': u'Hull',
                         'turret': u'Turret',
                         'models': u'Armor Models'}},
 'penetration': {'title': u'Penetration and Ricochets',
                 'description': u'Penetration calculations, normalization, impact angles, and ricochets.',
                 'keywords': ['penetration',
                              'piercing',
                              'ricochet',
                              'normalization',
                              'impactangle',
                              'armorpenetration',
                              'penetrationpower'],
                 'subthemes': {'calculation': u'Penetration Calculation',
                               'angles': u'Angles and Normalization',
                               'ricochet': u'Ricochets'}},
 'damage': {'title': u'Damage and Destruction',
            'description': u'Damage, hits, destruction, health, and critical damage.',
            'keywords': ['damage',
                         'health',
                         'hit',
                         'critical',
                         'destroy',
                         'destruction',
                         'shotresult',
                         'hitdirection'],
            'subthemes': {'hit': u'Hits',
                          'critical': u'Critical Damage',
                          'health': u'Health'}},
 'ballistics': {'title': u'Ballistics and Shells',
                'description': u'Shells, trajectories, projectile velocity, and firing physics.',
                'keywords': ['shell',
                             'projectile',
                             'ballistic',
                             'trajectory',
                             'shellspeed',
                             'gravity',
                             'muzzlevelocity'],
                'subthemes': {'shells': u'Shell Types',
                              'trajectory': u'Trajectories'}},
 'vehicle': {'title': u'Vehicles',
             'description': u'Tanks, characteristics, components, and vehicle state.',
             'keywords': ['vehicle',
                          'tank',
                          'vehicledesc',
                          'vehicleid',
                          'vehicleinfo',
                          'vehicleappearance'],
             'subthemes': {'identity': u'Vehicle Identification',
                           'state': u'Vehicle State'}},
 'vehicle_physics': {'title': u'Vehicle Physics and Movement',
                     'description': u'Movement, speed, mass, traction, and physics models.',
                     'keywords': ['physics',
                                  'movement',
                                  'speed',
                                  'acceleration',
                                  'friction',
                                  'suspension',
                                  'track',
                                  'chassis',
                                  'enginepower'],
                     'subthemes': {'movement': u'Movement',
                                   'suspension': u'Suspension',
                                   'engine': u'Engine'}},
 'turrets_guns': {'title': u'Turrets and Guns',
                  'description': u'Guns, turrets, gun depression angles, and firing parameters.',
                  'keywords': ['turret',
                               'gun',
                               'gunrotator',
                               'gunmarker',
                               'gunreload',
                               'gunrotation',
                               'elevation',
                               'depression'],
                  'subthemes': {'turret': u'Turrets',
                                'gun': u'Guns',
                                'rotation': u'Gun Aiming'}},
 'crew': {'title': u'Crew and Skills',
          'description': u'Crew members, roles, skills, and perks.',
          'keywords': ['crew',
                       'commander',
                       'gunner',
                       'driver',
                       'radioman',
                       'loader',
                       'perk',
                       'skill',
                       'qualification'],
          'subthemes': {'members': u'Crew Members',
                        'skills': u'Skills'}},
 'equipment': {'title': u'Equipment and Consumables',
               'description': u'Modules, equipment, upgrades, and consumable items.',
               'keywords': ['equipment',
                            'consumable',
                            'device',
                            'booster',
                            'battlebooster',
                            'optionaldevice',
                            'module'],
               'subthemes': {'modules': u'Modules',
                             'consumables': u'Consumables'}},
 'progression': {'title': u'Progression and Economy',
                 'description': u'Experience, credits, research, rewards, and account progression.',
                 'keywords': ['economy',
                              'credit',
                              'experience',
                              'research',
                              'progression',
                              'reward',
                              'achievement',
                              'currency'],
                 'subthemes': {'currency': u'Currencies',
                               'research': u'Research',
                               'rewards': u'Rewards'}},
 'battle': {'title': u'Battle Logic',
            'description': u'Battle states, game events, and combat subsystems.',
            'keywords': ['battle',
                         'arena',
                         'combat',
                         'battlelogic',
                         'battlecontroller',
                         'battlemanager'],
            'subthemes': {'lifecycle': u'Battle Lifecycle',
                          'logic': u'Battle Logic'}},
 'battle_modes': {'title': u'Battle Modes and Scenarios',
                  'description': u'Random, training, team, and special game modes.',
                  'keywords': ['battlemode',
                               'gamemode',
                               'scenario',
                               'training',
                               'ranked',
                               'clanbattle',
                               'eventbattle',
                               'mode'],
                  'subthemes': {'modes': u'Modes',
                                'scenarios': u'Scenarios'}},
 'matchmaking': {'title': u'Matchmaker and Matchmaking',
                 'description': u'Team selection, queues, battle tiers, and balance.',
                 'keywords': ['matchmaker',
                              'matchmaking',
                              'queue',
                              'roster',
                              'teamcomposition',
                              'battlelevel',
                              'balancing'],
                 'subthemes': {'queue': u'Queues',
                               'teams': u'Teams'}},
 'detection': {'title': u'Detection and Visibility',
               'description': u'Spotting, concealment, view range, and object visibility.',
               'keywords': ['visibility',
                            'detect',
                            'spotted',
                            'spotting',
                            'concealment',
                            'camouflage',
                            'viewrange',
                            'observation'],
               'subthemes': {'spotting': u'Detection',
                             'visibility': u'Visibility'}},
 'gui': {'title': u'User Interface',
         'description': u'Windows, panels, UI components, and interface interaction.',
         'keywords': ['gui',
                      'window',
                      'dialog',
                      'panel',
                      'widget',
                      'view',
                      'screen',
                      'flash',
                      'scaleform',
                      'component'],
         'subthemes': {'windows': u'Windows and Dialogs',
                       'panels': u'Panels',
                       'widgets': u'Widgets'}},
 'hud': {'title': u'Battle Interface and HUD',
         'description': u'Battle HUD, markers, indicators, and combat widgets.',
         'keywords': ['hud',
                      'battlepanel',
                      'battleindicator',
                      'marker',
                      'damagepanel',
                      'minimap',
                      'vehiclemarker',
                      'battlewidget'],
         'subthemes': {'markers': u'Markers',
                       'indicators': u'Indicators',
                       'minimap': u'Minimap'}},
 'hangar': {'title': u'Hangar and Garage',
            'description': u'Hangar, vehicle carousel, preview, and garage screens.',
            'keywords': ['hangar',
                         'garage',
                         'carousel',
                         'vehiclepreview',
                         'hangarvehicle',
                         'customization'],
            'subthemes': {'garage': u'Garage',
                          'preview': u'Preview'}},
 'input': {'title': u'Controls and Input',
           'description': u'Keyboard, mouse, hotkeys, and input handling.',
           'keywords': ['keyboard',
                        'mouse',
                        'input',
                        'keyevent',
                        'hotkey',
                        'shortcut',
                        'keypress',
                        'bindkey'],
           'subthemes': {'keyboard': u'Keyboard',
                         'mouse': u'Mouse'}},
 'audio': {'title': u'Sound and Audio',
           'description': u'Sound events, effects, music, and voice.',
           'keywords': ['audio',
                        'sound',
                        'wwise',
                        'music',
                        'voice',
                        'soundevent',
                        'soundmanager'],
           'subthemes': {'events': u'Sound Events',
                         'resources': u'Audio Resources'}},
 'effects': {'title': u'Visual Effects',
             'description': u'Particles, firing effects, explosions, smoke, and rendering.',
             'keywords': ['effect',
                          'particle',
                          'explosion',
                          'smoke',
                          'muzzleflash',
                          'visualeffect',
                          'tracer'],
             'subthemes': {'particles': u'Particles',
                           'explosions': u'Explosions'}},
 'animation': {'title': u'Animation',
               'description': u'Animation systems, skeletons, clips, and timelines.',
               'keywords': ['animation',
                            'animator',
                            'skeleton',
                            'actionqueue',
                            'animationcallback',
                            'motion'],
               'subthemes': {'skeleton': u'Skeletal Animation',
                             'clips': u'Animation Clips'}},
 'maps': {'title': u'Maps and Environment',
          'description': u'Game maps, terrain, environment objects, and zones.',
          'keywords': ['map',
                       'terrain',
                       'landscape',
                       'worldeditor',
                       'environment',
                       'water',
                       'vegetation',
                       'zone'],
          'subthemes': {'terrain': u'Terrain',
                        'environment': u'Environment'}},
 'resources': {'title': u'Resources and Configuration',
               'description': u'Resource system, game files, and configuration.',
               'keywords': ['resmgr',
                            'resource',
                            'resources',
                            'config',
                            'configuration',
                            'section',
                            'package',
                            'settings'],
               'subthemes': {'loading': u'Resource Loading',
                             'virtual': u'Virtual File System'}},
 'xml_config': {'title': u'XML and Game Configuration',
                'description': u'XML schemas, configuration sections, and client settings.',
                'keywords': ['xml',
                             'attribute',
                             'node',
                             'section',
                             'configuration',
                             'descriptor',
                             'settings',
                             'definition'],
                'subthemes': {'definitions': u'Definitions',
                              'settings': u'Settings'}},
 'filesystem': {'title': u'File System and Packages',
                'description': u'Paths, virtual directories, PKG archives, and file access.',
                'keywords': ['filesystem',
                             'filemanager',
                             'path',
                             'directory',
                             'package',
                             'pkg',
                             'archive',
                             'opensection'],
                'subthemes': {'paths': u'Paths and Directories',
                              'packages': u'Packages'}},
 'network': {'title': u'Networking and Protocols',
             'description': u'Network connections, transport, and protocols.',
             'keywords': ['network',
                          'socket',
                          'protocol',
                          'packet',
                          'connection',
                          'transport',
                          'tcp',
                          'udp'],
             'subthemes': {'transport': u'Transport',
                           'protocol': u'Protocols'}},
 'client_server': {'title': u'Client-Server Communication',
                   'description': u'RPC, requests, responses, synchronization, and server calls.',
                   'keywords': ['server',
                                'client',
                                'rpc',
                                'request',
                                'response',
                                'remote',
                                'call',
                                'synchronize',
                                'sync'],
                   'subthemes': {'rpc': u'Remote Calls',
                                 'sync': u'Synchronization'}},
 'bigworld': {'title': u'BigWorld Engine',
              'description': u'Core mechanisms and subsystems of the BigWorld engine.',
              'keywords': ['bigworld',
                           'bw_',
                           'bw.',
                           'entity',
                           'spaceid',
                           'cellapp',
                           'baseapp',
                           'clientapp'],
              'subthemes': {'engine': u'Engine Core',
                            'entities': u'Entities'}},
 'entities': {'title': u'Entities and Components',
              'description': u'Entity, Avatar, components, and the object model.',
              'keywords': ['entity',
                           'avatar',
                           'component',
                           'controller',
                           'vehicleentity',
                           'playerentity'],
              'subthemes': {'entity': u'Entities',
                            'components': u'Components'}},
 'events': {'title': u'Events and Handlers',
            'description': u'Event model, callbacks, listeners, and observers.',
            'keywords': ['event',
                         'callback',
                         'handler',
                         'listener',
                         'observer',
                         'subscribe',
                         'notify'],
            'subthemes': {'handlers': u'Handlers',
                          'listeners': u'Listeners'}},
 'timers': {'title': u'Timers and Scheduling',
            'description': u'Timers, delayed calls, and recurring tasks.',
            'keywords': ['timer',
                         'schedule',
                         'scheduled',
                         'delay',
                         'tick',
                         'timeout',
                         'periodic'],
            'subthemes': {'timers': u'Timers',
                          'tasks': u'Tasks'}},
 'logging': {'title': u'Logging and Diagnostics',
             'description': u'Logs, debugging, diagnostics, and error handling.',
             'keywords': ['log',
                          'logger',
                          'logging',
                          'debug',
                          'traceback',
                          'diagnostic',
                          'exception',
                          'warning'],
             'subthemes': {'logging': u'Logs',
                           'debug': u'Debugging'}},
 'security': {'title': u'Security and Validation',
              'description': u'Access checks, validation, and safeguards.',
              'keywords': ['security',
                           'permission',
                           'auth',
                           'validate',
                           'validation',
                           'checksum',
                           'integrity'],
              'subthemes': {'validation': u'Validation',
                            'access': u'Access'}},
 'localization': {'title': u'Localization and Text',
                  'description': u'Localized strings, languages, fonts, and formatting.',
                  'keywords': ['localization',
                               'locale',
                               'translation',
                               'language',
                               'text',
                               'font',
                               'unicode',
                               'utf8',
                               'utf_8'],
                  'subthemes': {'strings': u'Strings',
                                'fonts': u'Fonts'}},
 'platform': {'title': u'Platform and System Integration',
              'description': u'Operating systems, processes, system services, and platform APIs.',
              'keywords': ['platform',
                           'windows',
                           'linux',
                           'process',
                           'subprocess',
                           'registry',
                           'system'],
              'subthemes': {'os': u'Operating System',
                            'process': u'Processes'}},
 'analytics': {'title': u'Statistics and Analytics',
               'description': u'Counters, statistics, telemetry, and metrics.',
               'keywords': ['statistics',
                            'statistic',
                            'analytics',
                            'telemetry',
                            'metric',
                            'counter',
                            'performance'],
               'subthemes': {'metrics': u'Metrics',
                             'telemetry': u'Telemetry'}},
 'missions': {'title': u'Missions and Objectives',
              'description': u'Battle missions, campaigns, completion conditions, and mission rewards.',
              'keywords': ['mission',
                           'personalmission',
                           'campaign',
                           'quest',
                           'objective',
                           'missioncondition',
                           'operation'],
              'subthemes': {'personal': u'Personal Missions',
                            'campaigns': u'Campaigns',
                            'conditions': u'Conditions'}},
 'customization': {'title': u'Vehicle Customization',
                   'description': u'Styles, camouflage, decals, inscriptions, and vehicle appearance.',
                   'keywords': ['customization',
                                'customisation',
                                'camouflage',
                                'camo',
                                'style',
                                'decal',
                                'inscription',
                                'paint',
                                'appearance'],
                   'subthemes': {'styles': u'Styles',
                                 'camouflage': u'Camouflage',
                                 'decals': u'Decals and Inscriptions'}},
 'clans': {'title': u'Clans and Team Play',
           'description': u'Clan features, strongholds, tournaments, and team modes.',
           'keywords': ['clan',
                        'stronghold',
                        'skirmish',
                        'tournament',
                        'legionnaire',
                        'clanbattle',
                        'clanmember'],
           'subthemes': {'stronghold': u'Stronghold',
                         'tournaments': u'Tournaments',
                         'members': u'Members'}},
 'store': {'title': u'Store and Purchases',
           'description': u'Store, offers, bundles, premium features, and transactions.',
           'keywords': ['shop',
                        'store',
                        'premium',
                        'bundle',
                        'purchase',
                        'offer',
                        'transaction',
                        'goodie',
                        'product'],
           'subthemes': {'offers': u'Offers',
                         'transactions': u'Purchases',
                         'premium': u'Premium'}},
 'replay': {'title': u'Replays and Battle Recording',
            'description': u'Recording, storage, playback, and replay analysis.',
            'keywords': ['replay',
                         'recorder',
                         'recording',
                         'playback',
                         'battlehistory',
                         'replaymanager'],
            'subthemes': {'recording': u'Recording',
                          'playback': u'Playback'}},
 'social': {'title': u'Social Features and Communication',
            'description': u'Chat, friends, contacts, invitations, and notifications.',
            'keywords': ['chat',
                         'friend',
                         'contact',
                         'invite',
                         'notification',
                         'messenger',
                         'social',
                         'communication'],
            'subthemes': {'chat': u'Chat',
                          'friends': u'Friends',
                          'notifications': u'Notifications'}},
 'camera': {'title': u'Camera and View',
            'description': u'Cameras, third-person views, zoom, and view controls.',
            'keywords': ['camera',
                         'thirdperson',
                         'firstperson',
                         'cameracontroller',
                         'cameramatrix',
                         'freecamera'],
            'subthemes': {'modes': u'Camera Modes',
                          'control': u'Camera Controls'}},
 'rendering': {'title': u'Graphics and Rendering',
               'description': u'Rendering, materials, textures, shaders, models, and lighting.',
               'keywords': ['render',
                            'renderer',
                            'rendering',
                            'material',
                            'texture',
                            'shader',
                            'lighting',
                            'mesh',
                            'graphics',
                            'drawcall'],
               'subthemes': {'materials': u'Materials and Textures',
                             'shaders': u'Shaders',
                             'lighting': u'Lighting'}},
 'python_api': {'title': u'Python API and Object Model',
                'description': u'Modules, decorators, descriptors, introspection, and Python mechanisms.',
                'keywords': ['decorator',
                             'metaclass',
                             'descriptor',
                             'introspection',
                             'introspect',
                             'inspect',
                             'importlib',
                             'builtins',
                             'callable',
                             'codeobject',
                             'functionobject'],
                'subthemes': {'introspection': u'Introspection',
                              'object_model': u'Object Model',
                              'modules': u'Modules and Imports'}},
 'unclassified': {'title': u'Unclassified',
                  'description': u'Entities without sufficient evidence for reliable topic classification.',
                  'keywords': [],
                  'subthemes': {'review': u'Needs Review'}}}

def _text(value):
    """Return Unicode safely on Python 2.7 and text on Python 3.
    
    All arbitrary values are first converted to a byte representation and
    decoded with replacement. This deliberately avoids Python 2's implicit
    ASCII conversion, including for custom objects and malformed REPL strings.
    """
    if value is None:
        return u''
    else:
        try:
            if isinstance(value, unicode):
                return value
        except NameError:
            if isinstance(value, str):
                return value

        try:
            raw = str(value)
        except Exception:
            try:
                raw = repr(value)
            except Exception:
                return u''

        try:
            return raw.decode('utf-8', 'replace')
        except AttributeError:
            try:
                return raw.decode('utf-8', 'replace')
            except Exception:
                return u''

        except Exception:
            try:
                return raw.decode('latin-1', 'replace')
            except Exception:
                return u''

        return


def _safe_id(value):
    return hashlib.sha1(_text(value).encode('utf-8', 'replace')).hexdigest()


def _json_bytes(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True).encode('utf-8')


def _atomic_write(path, data):
    parent = os.path.dirname(path)
    if not os.path.isdir(parent):
        os.makedirs(parent)
    fd, temp_path = tempfile.mkstemp(prefix='.tmp_', dir=parent)
    try:
        stream = os.fdopen(fd, 'wb')
        try:
            stream.write(data)
            stream.flush()
            try:
                os.fsync(stream.fileno())
            except Exception:
                pass

        finally:
            stream.close()

        backup = path + '.old'
        if os.path.exists(backup):
            os.remove(backup)
        if os.path.exists(path):
            os.rename(path, backup)
        try:
            os.rename(temp_path, path)
            if os.path.exists(backup):
                os.remove(backup)
        except Exception:
            if os.path.exists(backup) and not os.path.exists(path):
                os.rename(backup, path)
            raise

    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


def _write_jsonl(path, rows):
    chunks = []
    for row in rows:
        chunks.append(_json_bytes(row) + '\n')

    _atomic_write(path, ''.join(chunks))


def _replace_jsonl(path, rows):
    if rows:
        _write_jsonl(path, rows)
    elif os.path.exists(path):
        os.remove(path)


class ThematicStore(object):

    def __init__(self, root, themes):
        self.root = root
        self.themes = themes
        self.lock = threading.RLock()
        self.save_count = 0
        self.sources_dir = os.path.join(root, 'sources', 'by_source')
        self.objects_dir = os.path.join(root, 'objects', 'by_source')
        self.relationships_dir = os.path.join(root, 'relationships', 'by_source')
        self.examples_dir = os.path.join(root, 'documentation', 'examples', 'by_source')
        self.errors_dir = os.path.join(root, 'sources', 'errors', 'by_source')
        self.themes_dir = os.path.join(root, 'themes')
        for path in (self.sources_dir,
         self.objects_dir,
         self.relationships_dir,
         self.examples_dir,
         self.errors_dir,
         self.themes_dir):
            if not os.path.isdir(path):
                os.makedirs(path)

        self._write_theme_catalog()
        self._write_manifest()

    def _write_theme_catalog(self):
        catalog = {}
        for theme_id, theme in self.themes.items():
            catalog[theme_id] = {'title': theme.get('title', theme_id),
             'description': theme.get('description', ''),
             'subthemes': theme.get('subthemes', {})}

        _atomic_write(os.path.join(self.root, 'themes', 'catalog.json'), _json_bytes(catalog))

    def _write_manifest(self):
        manifest = {'format': 'wot-thematic-knowledge-v1',
         'schema_version': 1,
         'updated_at': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
         'storage_model': 'source-shards-jsonl',
         'authoritative': True,
         'sqlite_role': 'local-gui-index',
         'entity_identity': 'sha1(source_path + qualified_name)',
         'themes': sorted(self.themes.keys())}
        _atomic_write(os.path.join(self.root, 'manifest.json'), _json_bytes(manifest))

    def object_id(self, source_path, qualified_name):
        return _safe_id(_text(source_path) + u'\n' + _text(qualified_name))

    def save_result(self, result, object_themes):
        source_path = _text(result.get('path', ''))
        if not source_path:
            return
        source_key = _safe_id(source_path)
        source_record = {'path': source_path,
         'file_type': result.get('file_type', ''),
         'size': result.get('size', 0),
         'modified': result.get('modified', 0),
         'sha1': result.get('sha1', ''),
         'scan_status': 'ERROR' if result.get('error') else 'OK',
         'scanned_at': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        objects = []
        theme_rows = {}
        for obj in result.get('objects', []):
            record = dict(obj)
            qname = record.get('qualified_name', '')
            oid = self.object_id(source_path, qname)
            record['id'] = oid
            record['source_file'] = source_path
            objects.append(record)
            for theme_id in object_themes.get(qname, ['unclassified']):
                theme_rows.setdefault(theme_id, []).append({'object_id': oid,
                 'qualified_name': qname,
                 'kind': record.get('kind', ''),
                 'module': record.get('module', ''),
                 'source_file': source_path,
                 'confidence': 0.5,
                 'evidence': 'classified_from_symbol_and_source'})

        relationships = []
        for rel in result.get('relationships', []):
            record = dict(rel)
            record['source_file'] = record.get('source_file') or source_path
            relationships.append(record)

        examples = []
        for example in result.get('examples', []):
            record = dict(example)
            record['source_file'] = record.get('source_file') or source_path
            examples.append(record)

        errors = []
        if result.get('error'):
            errors.append({'category': 'STATIC',
             'target': source_path,
             'error': result.get('error')})
        with self.lock:
            source_meta_path = os.path.join(self.sources_dir, source_key + '.json')
            old_theme_ids = []
            if os.path.exists(source_meta_path):
                try:
                    with open(source_meta_path, 'rb') as stream:
                        old_meta = json.loads(stream.read().decode('utf-8'))
                    old_theme_ids = old_meta.get('theme_ids', [])
                except Exception:
                    old_theme_ids = []

            source_record['theme_ids'] = sorted(theme_rows.keys())
            _replace_jsonl(os.path.join(self.objects_dir, source_key + '.jsonl'), objects)
            _replace_jsonl(os.path.join(self.relationships_dir, source_key + '.jsonl'), relationships)
            _replace_jsonl(os.path.join(self.examples_dir, source_key + '.jsonl'), examples)
            _replace_jsonl(os.path.join(self.errors_dir, source_key + '.jsonl'), errors)
            for theme_id in set(old_theme_ids) | set(theme_rows.keys()):
                theme_path = os.path.join(self.themes_dir, theme_id, 'by_source', source_key + '.jsonl')
                rows = theme_rows.get(theme_id, [])
                if rows:
                    _write_jsonl(theme_path, rows)
                elif os.path.exists(theme_path):
                    os.remove(theme_path)

            _atomic_write(source_meta_path, _json_bytes(source_record))
            self.save_count += 1
            if self.save_count % 100 == 0:
                self._write_manifest()

    def flush(self):
        with self.lock:
            self._write_manifest()

    def prune_missing(self, valid_paths):
        """
        Remove shards for source files that no longer exist in the project.
        Runtime REPL records are retained because they are not filesystem
        paths in the scanned project.
        """
        valid = set([ _text(path) for path in valid_paths ])
        removed = 0
        with self.lock:
            if not os.path.isdir(self.sources_dir):
                return 0
            for filename in os.listdir(self.sources_dir):
                if not filename.endswith('.json'):
                    continue
                source_key = filename[:-5]
                meta_path = os.path.join(self.sources_dir, filename)
                try:
                    with open(meta_path, 'rb') as stream:
                        record = json.loads(stream.read().decode('utf-8'))
                    source_path = _text(record.get('path', ''))
                except Exception:
                    source_path = ''

                if source_path.startswith('REPL://') or source_path in valid:
                    continue
                for folder, suffix in ((self.sources_dir, '.json'),
                 (self.objects_dir, '.jsonl'),
                 (self.relationships_dir, '.jsonl'),
                 (self.examples_dir, '.jsonl'),
                 (self.errors_dir, '.jsonl')):
                    target = os.path.join(folder, source_key + suffix)
                    if os.path.exists(target):
                        os.remove(target)

                for theme_id in self.themes:
                    target = os.path.join(self.themes_dir, theme_id, 'by_source', source_key + '.jsonl')
                    if os.path.exists(target):
                        os.remove(target)

                removed += 1

            if removed:
                self._write_manifest()
        return removed

    def old_hashes(self):
        result = {}
        if not os.path.isdir(self.sources_dir):
            return result
        for filename in os.listdir(self.sources_dir):
            if not filename.endswith('.json'):
                continue
            path = os.path.join(self.sources_dir, filename)
            try:
                with open(path, 'rb') as stream:
                    record = json.loads(stream.read().decode('utf-8'))
                source_path = record.get('path')
                digest = record.get('sha1')
                if source_path and digest:
                    result[source_path] = digest
            except Exception:
                continue

        return result

    def source_count(self):
        return len([ name for name in os.listdir(self.sources_dir) if name.endswith('.json') ])

    def stats(self):
        result = {}
        for name in ('objects', 'relationships', 'examples', 'sources', 'errors'):
            folder = {'objects': self.objects_dir,
             'relationships': self.relationships_dir,
             'examples': self.examples_dir,
             'sources': self.sources_dir,
             'errors': self.errors_dir}[name]
            result[name + '_shards'] = len([ item for item in os.listdir(folder) if item.endswith('.jsonl') or item.endswith('.json') ])

        theme_counts = {}
        for theme_id in self.themes:
            folder = os.path.join(self.themes_dir, theme_id, 'by_source')
            count = 0
            if os.path.isdir(folder):
                for filename in os.listdir(folder):
                    if filename.endswith('.jsonl'):
                        count += 1

            theme_counts[theme_id] = count

        result['theme_source_shards'] = theme_counts
        result['source_files'] = self.source_count()
        return result


def classify_thematic_text(text, file_type = None):
    """
    Conservative multi-label classification.
    Unknown symbols remain explicitly unclassified; Python files are not
    automatically assigned to a generic API theme.
    """
    try:
        value = _text(text).lower()
    except Exception:
        value = str(text).lower()

    value = value.replace('\\', '/')
    scores = {}
    for theme_id, theme in THEMATIC_THEMES.items():
        score = 0
        for keyword in theme.get('keywords', []):
            word = keyword.lower()
            if not word:
                continue
            if len(word) <= 3:
                import re
                if re.search('(^|[^a-z0-9_])' + re.escape(word) + '([^a-z0-9_]|$)', value):
                    score += 1
            elif word in value:
                score += 1

        if score:
            scores[theme_id] = score

    if file_type == 'xml':
        if 'xml_config' not in scores and ('<' in value or 'config' in value or 'settings' in value):
            scores['xml_config'] = 1
        if 'resources' not in scores:
            scores['resources'] = 1
    if not scores:
        return ['unclassified']
    ranked = sorted(scores.items(), key=lambda item: (-item[1], item[0]))
    highest = ranked[0][1]
    selected = [ theme_id for theme_id, score in ranked if score >= max(1, highest - 1) ][:5]
    return selected or ['unclassified']


def export_thematic_jsonl(source_root, destination):
    """
    Stream the authoritative source shards into portable consolidated JSONL.
    Output contains one canonical object dataset plus independent theme
    membership datasets. No SQLite data is needed for this export.
    """
    source_manifest_dir = os.path.join(source_root, 'sources', 'by_source')
    if not os.path.isdir(source_manifest_dir):
        raise RuntimeError('The thematic database is empty. Run a complete source scan first.')
    if not any((name.endswith('.json') for name in os.listdir(source_manifest_dir))):
        raise RuntimeError('The thematic database is empty. Run a complete source scan first.')
    if not os.path.isdir(destination):
        os.makedirs(destination)

    def merge_jsonl(folder, output_path):
        count = 0
        parent = os.path.dirname(output_path)
        if not os.path.isdir(parent):
            os.makedirs(parent)
        with open(output_path, 'wb') as output:
            if os.path.isdir(folder):
                for current, dirs, names in os.walk(folder):
                    dirs.sort()
                    for filename in sorted(names):
                        if not filename.endswith('.jsonl'):
                            continue
                        source_path = os.path.join(current, filename)
                        with open(source_path, 'rb') as source:
                            while True:
                                block = source.read(1048576)
                                if not block:
                                    break
                                output.write(block)
                                count += block.count('\n')

        return count

    counts = {}
    counts['objects'] = merge_jsonl(os.path.join(source_root, 'objects', 'by_source'), os.path.join(destination, 'objects', 'objects.jsonl'))
    counts['relationships'] = merge_jsonl(os.path.join(source_root, 'relationships', 'by_source'), os.path.join(destination, 'relationships', 'relationships.jsonl'))
    counts['examples'] = merge_jsonl(os.path.join(source_root, 'documentation', 'examples', 'by_source'), os.path.join(destination, 'documentation', 'examples.jsonl'))
    counts['scan_errors'] = merge_jsonl(os.path.join(source_root, 'sources', 'errors', 'by_source'), os.path.join(destination, 'sources', 'scan_errors.jsonl'))
    source_output = os.path.join(destination, 'sources', 'source_files.jsonl')
    if not os.path.isdir(os.path.dirname(source_output)):
        os.makedirs(os.path.dirname(source_output))
    source_count = 0
    with open(source_output, 'wb') as output:
        source_dir = os.path.join(source_root, 'sources', 'by_source')
        if os.path.isdir(source_dir):
            for filename in sorted(os.listdir(source_dir)):
                if not filename.endswith('.json'):
                    continue
                try:
                    with open(os.path.join(source_dir, filename), 'rb') as source:
                        record = json.loads(source.read().decode('utf-8'))
                    output.write(_json_bytes(record) + '\n')
                    source_count += 1
                except Exception:
                    continue

    counts['source_files'] = source_count
    theme_counts = {}
    for theme_id in sorted(THEMATIC_THEMES.keys()):
        theme_counts[theme_id] = merge_jsonl(os.path.join(source_root, 'themes', theme_id, 'by_source'), os.path.join(destination, 'themes', theme_id + '.jsonl'))

    manifest = {'package_format': 'wot-thematic-research-package-v1',
     'schema_version': 1,
     'exported_at': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
     'storage_model': 'source-shards-jsonl',
     'sqlite_included': False,
     'counts': counts,
     'theme_memberships': theme_counts,
     'theme_catalog': THEMATIC_THEMES}
    with open(os.path.join(destination, 'manifest.json'), 'wb') as stream:
        stream.write(_json_bytes(manifest))
    readme = 'WoT API Browser - Thematic Research Data\n=========================================\n\nThe JSONL files in objects/, relationships/, sources/ and documentation/ are the canonical datasets.\nthemes/*.jsonl contains references to canonical object IDs; objects are not duplicated in theme datasets.\nThe local SQLite database is not included; JSONL is the canonical data.\nSee manifest.json for record counts and theme membership counts.\n'
    with open(os.path.join(destination, 'README.txt'), 'wb') as stream:
        stream.write(readme.encode('utf-8'))
    return manifest


RESEARCH_PACKAGE_GROUPS = {'graphics_visualization': {'title': u'Graphics and Rendering',
                            'themes': ['rendering',
                                       'camera',
                                       'effects',
                                       'animation',
                                       'gui',
                                       'hud',
                                       'maps',
                                       'resources',
                                       'customization']},
 'vehicles_physics': {'title': u'Vehicles and Physics',
                      'themes': ['vehicle',
                                 'vehicle_physics',
                                 'turrets_guns',
                                 'crew',
                                 'equipment',
                                 'hangar']},
 'armor_ballistics': {'title': u'Armor, Penetration, and Ballistics',
                      'themes': ['aiming',
                                 'armor',
                                 'penetration',
                                 'damage',
                                 'ballistics']},
 'battle_mechanics': {'title': u'Battle Mechanics',
                      'themes': ['progression',
                                 'battle',
                                 'battle_modes',
                                 'matchmaking',
                                 'detection',
                                 'missions',
                                 'replay']},
 'interface_controls': {'title': u'Interface and Controls',
                        'themes': ['gui',
                                   'hud',
                                   'input',
                                   'localization',
                                   'social',
                                   'clans',
                                   'store',
                                   'platform',
                                   'analytics']},
 'python_bigworld': {'title': u'Python API and BigWorld',
                     'themes': ['filesystem',
                                'bigworld',
                                'entities',
                                'events',
                                'timers',
                                'logging',
                                'python_api',
                                'xml_config']},
 'network_security': {'title': u'Networking and Security',
                      'themes': ['network', 'client_server', 'security']},
 'audio': {'title': u'Sound and Audio',
           'themes': ['audio']},
 'unclassified': {'title': u'Unclassified',
                  'themes': ['unclassified']},
 'all': {'title': u'All Topics',
         'themes': []}}

def _read_jsonl_records(path):
    if not os.path.isfile(path):
        return
    with open(path, 'rb') as stream:
        for raw_line in stream:
            if not raw_line.strip():
                continue
            try:
                yield json.loads(raw_line.decode('utf-8'))
            except Exception:
                continue


def filter_thematic_export(source_dir, destination, theme_ids, group_title):
    """Create a self-contained thematic subset from a portable export."""
    selected_ids = set()
    selected_names = set()
    selected_sources = set()
    for theme_id in theme_ids:
        membership_path = os.path.join(source_dir, 'themes', theme_id + '.jsonl')
        for record in _read_jsonl_records(membership_path) or []:
            object_id = record.get('object_id')
            if object_id:
                selected_ids.add(object_id)
            name = record.get('qualified_name')
            if name:
                selected_names.add(name)
            source_file = record.get('source_file')
            if source_file:
                selected_sources.add(source_file)

    if not selected_ids:
        raise RuntimeError('No objects were found in the selected topic group. Make sure scanning has completed and the database contains data.')
    if not os.path.isdir(destination):
        os.makedirs(destination)
    object_path = os.path.join(source_dir, 'objects', 'objects.jsonl')
    object_out = os.path.join(destination, 'objects', 'objects.jsonl')
    if not os.path.isdir(os.path.dirname(object_out)):
        os.makedirs(os.path.dirname(object_out))
    object_count = 0
    with open(object_out, 'wb') as output:
        for record in _read_jsonl_records(object_path) or []:
            if record.get('id') in selected_ids:
                output.write(_json_bytes(record) + '\n')
                object_count += 1
                if record.get('qualified_name'):
                    selected_names.add(record['qualified_name'])
                if record.get('source_file'):
                    selected_sources.add(record['source_file'])

    relationship_path = os.path.join(source_dir, 'relationships', 'relationships.jsonl')
    relationship_out = os.path.join(destination, 'relationships', 'relationships.jsonl')
    if not os.path.isdir(os.path.dirname(relationship_out)):
        os.makedirs(os.path.dirname(relationship_out))
    relationship_count = 0
    with open(relationship_out, 'wb') as output:
        for record in _read_jsonl_records(relationship_path) or []:
            if record.get('source_name') in selected_names or record.get('target_name') in selected_names or record.get('source_file') in selected_sources:
                output.write(_json_bytes(record) + '\n')
                relationship_count += 1

    examples_path = os.path.join(source_dir, 'documentation', 'examples.jsonl')
    examples_out = os.path.join(destination, 'documentation', 'examples.jsonl')
    if not os.path.isdir(os.path.dirname(examples_out)):
        os.makedirs(os.path.dirname(examples_out))
    example_count = 0
    with open(examples_out, 'wb') as output:
        for record in _read_jsonl_records(examples_path) or []:
            if record.get('object_name') in selected_names or record.get('source_file') in selected_sources:
                output.write(_json_bytes(record) + '\n')
                example_count += 1

    source_path = os.path.join(source_dir, 'sources', 'source_files.jsonl')
    source_out = os.path.join(destination, 'sources', 'source_files.jsonl')
    if not os.path.isdir(os.path.dirname(source_out)):
        os.makedirs(os.path.dirname(source_out))
    source_count = 0
    with open(source_out, 'wb') as output:
        for record in _read_jsonl_records(source_path) or []:
            if record.get('path') in selected_sources:
                output.write(_json_bytes(record) + '\n')
                source_count += 1

    theme_counts = {}
    theme_dir = os.path.join(destination, 'themes')
    if not os.path.isdir(theme_dir):
        os.makedirs(theme_dir)
    for filename in sorted(os.listdir(os.path.join(source_dir, 'themes'))):
        if not filename.endswith('.jsonl'):
            continue
        theme_id = filename[:-6]
        input_path = os.path.join(source_dir, 'themes', filename)
        output_path = os.path.join(theme_dir, filename)
        count = 0
        with open(output_path, 'wb') as output:
            for record in _read_jsonl_records(input_path) or []:
                if record.get('object_id') in selected_ids:
                    output.write(_json_bytes(record) + '\n')
                    count += 1

        if count:
            theme_counts[theme_id] = count
        elif os.path.exists(output_path):
            os.remove(output_path)

    source_manifest = {}
    manifest_path = os.path.join(source_dir, 'manifest.json')
    try:
        with open(manifest_path, 'rb') as stream:
            source_manifest = json.loads(stream.read().decode('utf-8'))
    except Exception:
        source_manifest = {}

    source_manifest['package_format'] = 'wot-thematic-research-package-v1'
    source_manifest['package_scope'] = 'selected_theme_group'
    source_manifest['selected_group'] = group_title
    source_manifest['selected_theme_ids'] = list(theme_ids)
    source_manifest['sqlite_included'] = False
    source_manifest['counts'] = {'objects': object_count,
     'relationships': relationship_count,
     'examples': example_count,
     'source_files': source_count}
    source_manifest['theme_memberships'] = theme_counts
    with open(os.path.join(destination, 'manifest.json'), 'wb') as stream:
        stream.write(_json_bytes(source_manifest))
    readme = 'WoT API Browser - Thematic Research Package\n=============================================\n\nSelected group: %s\nSelected theme IDs: %s\n\nObjects are canonical records. themes/*.jsonl contains membership\nreferences and preserves cross-topic labels for included objects.\nRelationships and examples are limited to included objects and their\nsource files. SQLite is not included. See manifest.json.\n' % (to_unicode(group_title), ', '.join(theme_ids))
    with open(os.path.join(destination, 'README.txt'), 'wb') as stream:
        stream.write(readme.encode('utf-8', 'replace'))
    return source_manifest


class KnowledgeSearchIndex(object):
    """Disposable SQLite index rebuilt exclusively from authoritative JSONL."""

    def __init__(self, knowledge_root):
        self.root = knowledge_root
        self.db_path = os.path.join(knowledge_root, 'database', 'knowledge_index.sqlite')

    def rebuild(self):
        database_dir = os.path.dirname(self.db_path)
        if not os.path.isdir(database_dir):
            os.makedirs(database_dir)
        temp_path = self.db_path + '.building'
        for candidate in (temp_path, temp_path + '-journal'):
            if os.path.exists(candidate):
                try:
                    os.remove(candidate)
                except Exception:
                    pass

        connection = sqlite3.connect(temp_path)
        connection.row_factory = sqlite3.Row
        try:
            cursor = connection.cursor()
            cursor.execute('PRAGMA synchronous=OFF')
            cursor.execute('PRAGMA journal_mode=OFF')
            cursor.execute('CREATE TABLE objects (\n                id TEXT PRIMARY KEY, category TEXT, qualified_name TEXT,\n                name TEXT, kind TEXT, module TEXT, signature TEXT, doc TEXT,\n                repr_text TEXT, evidence TEXT, coverage TEXT, source_path TEXT,\n                source_line INTEGER, source_kind TEXT, attributes_text TEXT)')
            cursor.execute('CREATE TABLE object_sources (\n                id TEXT, source_path TEXT, source_kind TEXT,\n                source_line INTEGER, evidence TEXT, coverage TEXT,\n                PRIMARY KEY(id, source_path, source_kind))')
            cursor.execute('CREATE TABLE relationships (\n                source_name TEXT, target_name TEXT, relation_type TEXT,\n                evidence TEXT, source_file TEXT, source_path TEXT,\n                line_number INTEGER)')
            total = 0
            for category in ('entities', 'systems', 'modules', 'resources'):
                folder = os.path.join(self.root, category, 'by_source')
                if not os.path.isdir(folder):
                    continue
                for filename in sorted(os.listdir(folder)):
                    if not filename.endswith('.jsonl'):
                        continue
                    stream = open(os.path.join(folder, filename), 'rb')
                    try:
                        for raw_line in stream:
                            if not raw_line.strip():
                                continue
                            try:
                                record = json.loads(raw_line.decode('utf-8'))
                            except Exception:
                                continue

                            qname = _text(record.get('qualified_name') or record.get('name'))
                            if not qname:
                                continue
                            source = record.get('source') or {}
                            if not isinstance(source, dict):
                                source = {}
                            record_id = _text(record.get('id') or category + ':' + qname)
                            source_path = _text(source.get('path') or record.get('source_file'))
                            source_kind = _text(source.get('kind') or record.get('source_kind'))
                            try:
                                source_line = int(source.get('line') or record.get('line_number') or 0)
                            except Exception:
                                source_line = 0

                            values = (record_id,
                             category,
                             qname,
                             _text(record.get('name') or qname.split('.')[-1]),
                             _text(record.get('kind')),
                             _text(record.get('module')),
                             _text(record.get('signature')),
                             _text(record.get('doc')),
                             _text(record.get('repr_text')),
                             _text(record.get('evidence')),
                             _text(record.get('coverage')),
                             source_path,
                             source_line,
                             source_kind,
                             _text(record.get('attributes')))
                            cursor.execute('INSERT OR IGNORE INTO objects\n                                VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)', values)
                            cursor.execute('INSERT OR IGNORE INTO object_sources\n                                VALUES (?,?,?,?,?,?)', (record_id,
                             source_path,
                             source_kind,
                             source_line,
                             _text(record.get('evidence')),
                             _text(record.get('coverage'))))
                            cursor.execute("UPDATE objects SET\n                                doc=CASE WHEN length(?)>length(doc) THEN ? ELSE doc END,\n                                signature=CASE WHEN signature='' THEN ? ELSE signature END\n                                WHERE id=?", (_text(record.get('doc')),
                             _text(record.get('doc')),
                             _text(record.get('signature')),
                             record_id))
                            total += 1

                    finally:
                        stream.close()

            rel_folder = os.path.join(self.root, 'relationships', 'by_source')
            if os.path.isdir(rel_folder):
                for filename in sorted(os.listdir(rel_folder)):
                    if not filename.endswith('.jsonl'):
                        continue
                    stream = open(os.path.join(rel_folder, filename), 'rb')
                    try:
                        for raw_line in stream:
                            if not raw_line.strip():
                                continue
                            try:
                                rel = json.loads(raw_line.decode('utf-8'))
                            except Exception:
                                continue

                            cursor.execute('INSERT INTO relationships VALUES (?,?,?,?,?,?,?)', (_text(rel.get('source_name')),
                             _text(rel.get('target_name')),
                             _text(rel.get('relation_type')),
                             _text(rel.get('evidence')),
                             _text(rel.get('source_file')),
                             _text(rel.get('source_path')),
                             int(rel.get('line_number') or 0)))

                    finally:
                        stream.close()

            cursor.execute('CREATE INDEX idx_objects_qname ON objects(qualified_name)')
            cursor.execute('CREATE INDEX idx_objects_kind ON objects(kind)')
            cursor.execute('CREATE INDEX idx_rel_source ON relationships(source_name)')
            cursor.execute('CREATE INDEX idx_rel_target ON relationships(target_name)')
            connection.commit()
        finally:
            connection.close()

        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        os.rename(temp_path, self.db_path)
        return total

    def connect(self):
        if not os.path.isfile(self.db_path):
            return None
        else:
            connection = sqlite3.connect(self.db_path)
            connection.row_factory = sqlite3.Row
            return connection

    def counts(self):
        connection = self.connect()
        if connection is None:
            return {}
        else:
            try:
                rows = connection.execute('SELECT kind, COUNT(*) AS n FROM objects GROUP BY kind').fetchall()
                return dict([ (row['kind'] or 'other', row['n']) for row in rows ])
            finally:
                connection.close()

            return

    def search(self, query, kind = None, limit = 500):
        connection = self.connect()
        if connection is None:
            return []
        else:
            try:
                pattern = '%' + query + '%'
                sql = 'SELECT id, category, qualified_name, name, kind, module,\n                signature, doc, evidence, coverage, source_path, source_line,\n                source_kind FROM objects\n                WHERE (qualified_name LIKE ? OR name LIKE ? OR module LIKE ? OR doc LIKE ?)'
                params = [pattern,
                 pattern,
                 pattern,
                 pattern]
                if kind:
                    sql += ' AND kind=?'
                    params.append(kind)
                sql += ' ORDER BY kind, qualified_name LIMIT ?'
                params.append(int(limit))
                return connection.execute(sql, params).fetchall()
            finally:
                connection.close()

            return

    def find_id_by_name(self, qualified_name):
        connection = self.connect()
        if connection is None:
            return
        else:
            try:
                row = connection.execute('SELECT id FROM objects WHERE qualified_name=? LIMIT 1', (qualified_name,)).fetchone()
                if row:
                    return row['id']
                return
            finally:
                connection.close()

            return

    def get_object(self, record_id):
        connection = self.connect()
        if connection is None:
            return (None, [], [])
        else:
            try:
                row = connection.execute('SELECT * FROM objects WHERE id=?', (record_id,)).fetchone()
                if row is None:
                    return (None, [], [])
                sources = connection.execute('SELECT * FROM object_sources WHERE id=? ORDER BY source_path', (record_id,)).fetchall()
                relations = connection.execute('SELECT * FROM relationships\n                WHERE source_name=? OR target_name=?\n                ORDER BY relation_type LIMIT 500', (row['qualified_name'], row['qualified_name'])).fetchall()
                return (row, sources, relations)
            finally:
                connection.close()

            return


class KnowledgeV2Store(object):
    """
    Entity-centric knowledge storage.
    
    JSONL source shards are authoritative. SQLite is a disposable,
    rebuildable GUI search index. Each shard is replaced atomically, so interrupted
    scans can safely resume by source.
    """
    SCHEMA_VERSION = 2
    CATEGORIES = ('entities', 'systems', 'modules', 'resources', 'relationships', 'raw_data')

    def __init__(self, root):
        self.root = root
        self.lock = threading.RLock()
        self.paths = {}
        for category in self.CATEGORIES:
            path = os.path.join(root, category)
            self.paths[category] = path
            if not os.path.isdir(path):
                os.makedirs(path)

        for name in ('checkpoints', 'logs', 'database'):
            path = os.path.join(root, name)
            if not os.path.isdir(path):
                os.makedirs(path)

        self.manifest_path = os.path.join(root, 'manifest.json')
        self.checkpoint_path = os.path.join(root, 'checkpoints', 'scan_state.json')
        if not os.path.isfile(self.manifest_path):
            self._write_manifest({'status': 'initialized',
             'sources': {},
             'record_counts': {}})

    def canonical_id(self, category, qualified_name):
        return _safe_id(_text(category) + u'\n' + _text(qualified_name))

    def _write_manifest(self, extra = None):
        manifest = {'format': 'wot-client-knowledge',
         'schema_version': self.SCHEMA_VERSION,
         'created_by': 'WoT Client Research Browser',
         'updated_at': datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),
         'storage': {'authoritative': 'source-sharded-jsonl',
                     'index': 'rebuildable-local-sqlite-gui-search-index',
                     'atomic_shards': True},
         'source_capabilities': {'decompiled_project': 'offline_text_source_analysis',
                                 'game_client_folder': 'loose_files_only',
                                 'pkg_and_wotmod_internals': 'requires_runtime_resmgr_inventory'},
         'categories': list(self.CATEGORIES),
         'evidence_levels': ['CONFIRMED_STATIC',
                             'CONFIRMED_RUNTIME',
                             'OBSERVED',
                             'INFERRED',
                             'UNKNOWN'],
         'coverage_states': ['FOUND',
                             'STATIC_ANALYZED',
                             'RUNTIME_LOADED',
                             'RUNTIME_INSPECTED',
                             'BEHAVIOR_OBSERVED',
                             'NEEDS_REVIEW']}
        if extra:
            manifest.update(extra)
        _atomic_write(self.manifest_path, _json_bytes(manifest))

    def save_source_shard(self, category, source_key, records):
        if category not in self.CATEGORIES:
            raise ValueError('Unsupported knowledge category: %s' % category)
        if not re.match('^[a-f0-9]{40}$', _text(source_key)):
            raise ValueError('source_key must be a SHA1 hex digest')
        normalized = []
        for item in records or []:
            record = dict(item)
            name = record.get('qualified_name') or record.get('name')
            if not record.get('id') and name:
                record['id'] = self.canonical_id(category, name)
            record.setdefault('category', category)
            record.setdefault('evidence', 'UNKNOWN')
            record.setdefault('coverage', 'FOUND')
            record.setdefault('source', {})
            normalized.append(record)

        path = os.path.join(self.paths[category], 'by_source', source_key + '.jsonl')
        with self.lock:
            _replace_jsonl(path, normalized)
        return len(normalized)

    def save_analysis_result(self, result, source_kind):
        source_path = _text(result.get('path', ''))
        source_key = _safe_id(source_kind + u'\\n' + source_path)
        file_type = _text(result.get('file_type', '')).lower()
        category = 'modules' if file_type in ('.py', '.pyw') else 'resources'
        records = []
        for item in result.get('objects', []):
            record = dict(item)
            qname = record.get('qualified_name') or record.get('name') or 'unknown'
            record['id'] = self.canonical_id(category, qname)
            record['category'] = category
            record['source'] = {'kind': source_kind,
             'path': source_path,
             'file_type': file_type,
             'sha1': result.get('sha1', ''),
             'line': record.get('line_number', 0)}
            if source_kind == 'runtime_repl':
                record['evidence'] = 'CONFIRMED_RUNTIME'
                record['coverage'] = 'RUNTIME_INSPECTED'
            else:
                record['evidence'] = 'CONFIRMED_STATIC'
                record['coverage'] = 'STATIC_ANALYZED'
            records.append(record)

        count = self.save_source_shard(category, source_key, records)
        relationship_rows = []
        for rel in result.get('relationships', []):
            row = dict(rel)
            row['source_kind'] = source_kind
            row['source_path'] = source_path
            row['evidence'] = row.get('evidence') or ('CONFIRMED_RUNTIME' if source_kind == 'runtime_repl' else 'CONFIRMED_STATIC')
            relationship_rows.append(row)

        self.save_source_shard('relationships', source_key, relationship_rows)
        source_record = {'source_key': source_key,
         'source_kind': source_kind,
         'path': source_path,
         'file_type': file_type,
         'size': result.get('size', 0),
         'modified': result.get('modified', 0),
         'sha1': result.get('sha1', ''),
         'scan_status': 'ERROR' if result.get('error') else 'OK',
         'object_count': count,
         'relationship_count': len(relationship_rows),
         'error': result.get('error', '')}
        self.save_source_shard('raw_data', source_key, [source_record])
        self.write_checkpoint({'status': 'running',
         'stage': 'source_analysis',
         'last_source_kind': source_kind,
         'last_source_path': source_path,
         'last_source_sha1': result.get('sha1', ''),
         'last_object_count': count,
         'last_relationship_count': len(relationship_rows)})
        return count

    def prune_missing(self, source_kind, valid_paths):
        valid = set([ _text(path) for path in valid_paths ])
        folder = os.path.join(self.paths['raw_data'], 'by_source')
        removed = 0
        if not os.path.isdir(folder):
            return 0
        for filename in os.listdir(folder):
            if not filename.endswith('.jsonl'):
                continue
            raw_path = os.path.join(folder, filename)
            try:
                with open(raw_path, 'rb') as stream:
                    rows = [ json.loads(line.decode('utf-8')) for line in stream if line.strip() ]
            except Exception:
                continue

            for row in rows:
                if row.get('source_kind') != source_kind:
                    continue
                source_path = _text(row.get('path', ''))
                if source_path in valid or source_path.startswith('REPL://'):
                    continue
                source_key = _text(row.get('source_key', ''))
                category = 'modules' if row.get('file_type') in ('.py', '.pyw') else 'resources'
                targets = (os.path.join(self.paths[category], 'by_source', source_key + '.jsonl'), os.path.join(self.paths['relationships'], 'by_source', source_key + '.jsonl'), raw_path)
                for target in targets:
                    if os.path.isfile(target):
                        try:
                            os.remove(target)
                        except Exception:
                            pass

                removed += 1

        return removed

    def save_error_record(self, category, target, error):
        source_key = _safe_id(_text(category) + u'\\n' + _text(target))
        row = {'category': _text(category),
         'target': _text(target),
         'error': _text(error),
         'evidence': 'UNKNOWN',
         'coverage': 'NEEDS_REVIEW'}
        path = os.path.join(self.paths['raw_data'], 'errors', source_key + '.jsonl')
        _write_jsonl(path, [row])

    def source_hashes(self, source_kind):
        result = {}
        folder = os.path.join(self.root, 'raw_data', 'by_source')
        if not os.path.isdir(folder):
            return result
        for filename in os.listdir(folder):
            if not filename.endswith('.jsonl'):
                continue
            path = os.path.join(folder, filename)
            try:
                with open(path, 'rb') as stream:
                    for line in stream:
                        row = json.loads(line.decode('utf-8'))
                        if row.get('source_kind') == source_kind:
                            result[row.get('path', '')] = row.get('sha1', '')

            except Exception:
                continue

        return result

    def write_checkpoint(self, state):
        payload = dict(state or {})
        payload['schema_version'] = self.SCHEMA_VERSION
        payload['updated_at'] = datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
        with self.lock:
            _atomic_write(self.checkpoint_path, _json_bytes(payload))

    def read_checkpoint(self):
        try:
            with open(self.checkpoint_path, 'rb') as stream:
                return json.loads(stream.read().decode('utf-8'))
        except Exception:
            return {}

    def flush(self, status = 'ready', extra = None):
        data = {'status': status}
        if extra:
            data.update(extra)
        with self.lock:
            self._write_manifest(data)


class KnowledgeScanAdapter(object):
    """No-op compatibility adapter: v2 JSONL remains the only scan writer."""

    def __init__(self, knowledge_store):
        self.knowledge_store = knowledge_store
        self._batch_depth = 0

    def begin_batch(self):
        self._batch_depth += 1

    def end_batch(self, commit = True):
        self._batch_depth = max(0, self._batch_depth - 1)

    def save_error(self, category, target, error):
        self.knowledge_store.save_error_record(category, target, error)

    def save_object(self, obj):
        return obj.get('id') or self.knowledge_store.canonical_id('modules', obj.get('qualified_name') or obj.get('name') or 'unknown')

    def assign_themes(self, object_id, themes, search_text = ''):
        return None

    def save_relationship(self, relationship):
        return None

    def save_example(self, example):
        return None

    def save_source_file(self, source_file):
        return None


APP_TITLE = 'WoT Client Research Browser'
DEFAULT_HOST = '127.0.0.1'
DEFAULT_PORT = 2222
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'WoT_Client_Knowledge')
NEW_KNOWLEDGE_DIR = os.path.join(BASE_DIR, 'WoT_Client_Knowledge_New')
CONFIG_DIR = os.path.join(DATA_DIR, 'config')
DATABASE_DIR = os.path.join(DATA_DIR, 'database')
LOG_DIR = os.path.join(DATA_DIR, 'logs')
EXPORT_DIR = os.path.join(DATA_DIR, 'exports')
BACKUP_DIR = os.path.join(DATA_DIR, 'backups')
DB_PATH = os.path.join(DATABASE_DIR, 'wot_api.db')
THEMATIC_DB_DIR = os.path.join(DATA_DIR, 'knowledge')
SETTINGS_PATH = os.path.join(CONFIG_DIR, 'settings.json')
LOG_PATH = os.path.join(LOG_DIR, 'application.log')
CONNECT_TIMEOUT = 5.0
REPL_TIMEOUT = 90.0
REPL_PAUSE_SECONDS = 0.05
MAX_SOURCE_FILE_SIZE = 4 * 1024 * 1024
MAX_SOURCE_FILES = 50000
MAX_REPL_MODULES = 12000
MAX_REPL_BATCH = 6
MAX_REPL_OBJECTS_PER_MODULE = 350
MAX_REPL_VFS_DIRECTORIES = 2500
MAX_REPL_VFS_ENTRIES_PER_DIRECTORY = 250
MAX_REPL_VFS_SECTIONS_PER_DIRECTORY = 12
MAX_REPL_VFS_SECTION_NODES = 180
MAX_REPL_RESPONSE_SIZE = 8 * 1024 * 1024
MAX_REPL_HEADER_SIZE = 128
MAX_REPL_COMMAND_SIZE = 2 * 1024 * 1024
SCHEMA_VERSION = 5
SOURCE_EXTENSIONS = set(['.py',
 '.pyw',
 '.xml',
 '.gui',
 '.def',
 '.json',
 '.ini',
 '.cfg',
 '.conf',
 '.yaml',
 '.yml',
 '.txt'])
SKIP_DIRS = set(['.git',
 '.svn',
 '__pycache__',
 '.idea',
 '.vs',
 'node_modules',
 'cache',
 'caches',
 'logs',
 'log'])
THEMES = {'aim': {'title': u'Reticles and Aiming',
         'description': u'Aiming systems, modes, markers, gun convergence, and information display.',
         'keywords': ['crosshair',
                      'reticle',
                      'aim',
                      'sniper',
                      'arcade',
                      'strategic',
                      'artillery',
                      'gunmarker',
                      'gun_marker',
                      'zoom',
                      'dispersion',
                      'accuracy',
                      'reloading',
                      'reload',
                      'aiming',
                      'sight'],
         'subthemes': {'modes': u'Aiming Modes',
                       'markers': u'Reticle Markers',
                       'accuracy': u'Gun Convergence and Dispersion',
                       'reload': u'Reloading',
                       'gui': u'Aiming Interface'}},
 'armor': {'title': u'Armor and Penetration',
           'description': u'Vehicle armor, armor plates, penetration, ricochets, and indicators.',
           'keywords': ['armor',
                        'armour',
                        'piercing',
                        'penetration',
                        'ricochet',
                        'normalization',
                        'shell',
                        'projectile',
                        'hull',
                        'turret',
                        'vehiclearmor',
                        'armorviewer',
                        'armor_viewer',
                        'hitangle',
                        'hit_angle'],
           'subthemes': {'model': u'Armor Model',
                         'penetration': u'Penetration and Ricochets',
                         'shells': u'Shells',
                         'indicators': u'Armor Indicators'}},
 'battle': {'title': u'Battle Mechanics',
            'description': u'Firing, hits, detection, vehicle state, and battle events.',
            'keywords': ['battle',
                         'combat',
                         'shot',
                         'shoot',
                         'fire',
                         'damage',
                         'hit',
                         'health',
                         'vehicle',
                         'gun',
                         'turret',
                         'ammo',
                         'shell',
                         'explosion',
                         'spotted',
                         'visibility',
                         'detect',
                         'equipment',
                         'consumable'],
            'subthemes': {'shooting': u'Firing and Hits',
                          'vehicle': u'Vehicles and State',
                          'detection': u'Detection',
                          'damage': u'Damage and Destruction'}},
 'gui': {'title': u'Interface and GUI',
         'description': u'Game interface, windows, panels, markers, and visual components.',
         'keywords': ['gui',
                      'view',
                      'window',
                      'panel',
                      'widget',
                      'flash',
                      'scaleform',
                      'hud',
                      'minimap',
                      'marker',
                      'dialog',
                      'screen',
                      'tooltip',
                      'overlay',
                      'component'],
         'subthemes': {'hud': u'Battle Interface',
                       'minimap': u'Minimap',
                       'markers': u'Vehicle Markers',
                       'windows': u'Windows and Dialogs'}},
 'vehicle': {'title': u'Vehicles and Models',
             'description': u'Vehicle models, characteristics, components, and visual representation.',
             'keywords': ['vehicle',
                          'chassis',
                          'engine',
                          'track',
                          'wheel',
                          'suspension',
                          'crew',
                          'tank',
                          'turret',
                          'vehicledata',
                          'vehicle_descr'],
             'subthemes': {'models': u'Vehicle Models',
                           'components': u'Components',
                           'characteristics': u'Characteristics'}},
 'audio': {'title': u'Sound and Audio',
           'description': u'Sound events, effects, playback, and audio resources.',
           'keywords': ['audio',
                        'sound',
                        'wwise',
                        'music',
                        'voice',
                        'soundevent'],
           'subthemes': {'events': u'Sound Events',
                         'resources': u'Audio Resources'}},
 'resources': {'title': u'Resources and Configuration',
               'description': u'XML, GUI, configuration, virtual resources, and resource managers.',
               'keywords': ['resmgr',
                            'resource',
                            'resources',
                            'config',
                            'configuration',
                            'xml',
                            'section',
                            'package',
                            'settings'],
               'subthemes': {'xml': u'XML and Configuration',
                             'loading': u'Resource Loading',
                             'virtual': u'Virtual File System'}},
 'network': {'title': u'Networking and Communication',
             'description': u'Network components, data exchange, and client-server communication.',
             'keywords': ['network',
                          'server',
                          'client',
                          'packet',
                          'message',
                          'rpc',
                          'request',
                          'response',
                          'connection'],
             'subthemes': {'communication': u'Data Exchange',
                           'protocol': u'Protocols'}},
 'api': {'title': u'BigWorld API and Architecture',
         'description': u'Common APIs, entities, inheritance, events, timers, and architecture.',
         'keywords': ['bigworld',
                      'entity',
                      'avatar',
                      'callback',
                      'timer',
                      'event',
                      'observer',
                      'controller',
                      'manager',
                      'component',
                      'interface'],
         'subthemes': {'bigworld': u'BigWorld',
                       'entities': u'Entity and Avatar',
                       'events': u'Events and Handlers',
                       'timers': u'Timers and Callbacks',
                       'architecture': u'Internal Architecture'}}}
MOD_RESEARCH_PROFILES = {'battle_mods': {'title': u'Battle Mods',
                 'themes': ['aiming',
                            'ballistics',
                            'damage',
                            'battle',
                            'detection',
                            'hud',
                            'gui',
                            'input',
                            'events',
                            'entities',
                            'camera',
                            'python_api',
                            'bigworld',
                            'timers',
                            'effects'],
                 'focus': u'Reticles, markers, HUD, battle data display, battle events, and update hooks.'},
 'hangar_mods': {'title': u'Hangar Mods',
                 'themes': ['hangar',
                            'vehicle',
                            'crew',
                            'equipment',
                            'gui',
                            'customization',
                            'progression',
                            'python_api',
                            'bigworld',
                            'events',
                            'entities',
                            'resources'],
                 'focus': u'Hangar controllers, vehicle state, carousel, panels, notifications, and lifecycle.'},
 'maps_positioning': {'title': u'Maps, Detection, and Positioning',
                      'themes': ['maps',
                                 'detection',
                                 'camera',
                                 'vehicle_physics',
                                 'entities',
                                 'battle',
                                 'hud',
                                 'python_api',
                                 'bigworld'],
                      'focus': u'Minimap, coordinates, visibility, space objects, camera, and positioning.'},
 'vehicle_mechanics': {'title': u'Vehicles and Game Mechanics',
                       'themes': ['vehicle',
                                  'vehicle_physics',
                                  'turrets_guns',
                                  'armor',
                                  'penetration',
                                  'damage',
                                  'ballistics',
                                  'crew',
                                  'equipment',
                                  'customization'],
                       'focus': u'Vehicle models, characteristics, armor, guns, modules, physics, and calculations.'},
 'crew_progression': {'title': u'Crew, Equipment, and Progression',
                      'themes': ['crew',
                                 'equipment',
                                 'progression',
                                 'missions',
                                 'vehicle',
                                 'store',
                                 'customization',
                                 'python_api'],
                      'focus': u'Crew, skills, equipment, consumables, economy, research, and rewards.'},
 'ui_interfaces': {'title': u'GUI, HUD, and Interfaces',
                   'themes': ['gui',
                              'hud',
                              'hangar',
                              'battle',
                              'input',
                              'localization',
                              'camera',
                              'python_api',
                              'events',
                              'resources'],
                   'focus': u'Views, windows, panels, widgets, interface controllers, and Python/UI communication.'},
 'python_api': {'title': u'Client Python API',
                'themes': ['python_api',
                           'entities',
                           'events',
                           'timers',
                           'logging',
                           'platform',
                           'bigworld',
                           'client_server',
                           'network',
                           'resources'],
                'focus': u'Modules, classes, functions, signatures, imports, calls, inheritance, and examples.'},
 'bigworld_engine': {'title': u'BigWorld and Internal Engine',
                     'themes': ['bigworld',
                                'entities',
                                'events',
                                'timers',
                                'vehicle_physics',
                                'camera',
                                'resources',
                                'network',
                                'client_server',
                                'python_api'],
                     'focus': u'Object model, entities, lifecycle, engine APIs, and internal systems.'},
 'resources_configs': {'title': u'Resources and Configuration',
                       'themes': ['resources',
                                  'xml_config',
                                  'filesystem',
                                  'localization',
                                  'animation',
                                  'effects',
                                  'audio',
                                  'maps',
                                  'customization'],
                       'focus': u'XML, ResMgr, virtual paths, PKG archives, resources, configuration, and loading.'},
 'debugging_tools': {'title': u'REPL, Diagnostics, and Tools',
                     'themes': ['logging',
                                'security',
                                'platform',
                                'network',
                                'client_server',
                                'python_api',
                                'bigworld',
                                'filesystem',
                                'events'],
                     'focus': u'Live object inspection, safe diagnostics, logs, REPL, and behavior verification.'},
 'mod_hooks': {'title': u'Hooks, Extensions, and Compatibility',
               'themes': ['python_api',
                          'events',
                          'entities',
                          'gui',
                          'hud',
                          'hangar',
                          'battle',
                          'bigworld',
                          'logging',
                          'platform'],
               'focus': u'Method interception and extension, subscriptions, original calls, dependencies, and conflicts.'},
 'build_install': {'title': u'Mod Packaging, Installation, and Compatibility',
                   'themes': ['filesystem',
                              'resources',
                              'xml_config',
                              'platform',
                              'python_api',
                              'logging',
                              'security',
                              'localization'],
                   'focus': u'WOTMOD, package structure, meta.xml, Python bytecode, installation, loading, and diagnostics.'}}
THEMES = THEMATIC_THEMES

def ensure_directories():
    for path in [DATA_DIR,
     CONFIG_DIR,
     DATABASE_DIR,
     LOG_DIR,
     EXPORT_DIR,
     BACKUP_DIR,
     NEW_KNOWLEDGE_DIR]:
        if not os.path.isdir(path):
            os.makedirs(path)

    KnowledgeV2Store(NEW_KNOWLEDGE_DIR)


def to_unicode(value):
    if value is None:
        return u''
    else:
        try:
            unicode_type = unicode
        except NameError:
            unicode_type = str

        if isinstance(value, unicode_type):
            return value
        try:
            return value.decode('utf-8')
        except Exception:
            try:
                return unicode_type(value, errors='replace')
            except Exception:
                return unicode_type(str(value))

        return


def json_dump(value):
    try:
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    except Exception:
        return '{}'


def json_load(value, default = None):
    if default is None:
        default = {}
    try:
        return json.loads(value)
    except Exception:
        return default

    return


def now_string():
    return datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')


def sha1_file(path):
    digest = hashlib.sha1()
    with open(path, 'rb') as stream:
        while True:
            data = stream.read(65536)
            if not data:
                break
            digest.update(data)

    return digest.hexdigest()


def log_message(message):
    try:
        ensure_directories()
        with open(LOG_PATH, 'ab') as stream:
            line = '[%s] %s\n' % (now_string(), to_unicode(message))
            try:
                line = line.encode('utf-8', 'replace')
            except Exception:
                pass

            stream.write(line)
    except Exception:
        pass


def relative_module_name(path, root):
    rel = os.path.relpath(path, root)
    rel = os.path.splitext(rel)[0]
    rel = rel.replace('\\', '.').replace('/', '.')
    if rel.endswith('.__init__'):
        rel = rel[:-9]
    return rel


def classify_text(text, file_type = None):
    text = to_unicode(text).lower()
    found = []
    for theme_id, theme in THEMES.items():
        score = 0
        for keyword in theme['keywords']:
            if keyword.lower() in text:
                score += 1

        if file_type == 'xml' and theme_id == 'resources':
            score += 1
        if score:
            found.append((score, theme_id))

    found.sort(reverse=True)
    if file_type == 'py' and not found:
        found.append((1, 'api'))
    return [ item[1] for item in found ]


SUBTHEME_KEYWORDS = {'modes': ['sniper',
           'arcade',
           'artillery',
           'strategic'],
 'markers': ['marker', 'crosshair', 'reticle'],
 'accuracy': ['accuracy', 'dispersion', 'aiming'],
 'reload': ['reload', 'reloading'],
 'gui': ['gui', 'flash', 'scaleform'],
 'model': ['armor',
           'armour',
           'hull',
           'turret'],
 'penetration': ['penetration', 'piercing', 'ricochet'],
 'shells': ['shell', 'projectile'],
 'indicators': ['indicator', 'marker'],
 'shooting': ['shot', 'shoot', 'fire'],
 'vehicle': ['vehicle', 'tank'],
 'detection': ['spotted', 'visibility', 'detect'],
 'damage': ['damage', 'health', 'hit'],
 'hud': ['hud', 'battle', 'panel'],
 'minimap': ['minimap'],
 'windows': ['window', 'dialog'],
 'bigworld': ['bigworld'],
 'entities': ['entity', 'avatar'],
 'events': ['event', 'handler'],
 'timers': ['timer', 'callback']}

def classify_subtheme(theme_id, text):
    text = to_unicode(text).lower()
    theme = THEMES.get(theme_id, {})
    subthemes = theme.get('subthemes', {})
    best = None
    best_score = 0
    for sub_id, words in SUBTHEME_KEYWORDS.items():
        if sub_id not in subthemes:
            continue
        score = 0
        for word in words:
            if word in text:
                score += 1

        if score > best_score:
            best_score = score
            best = sub_id

    return best


class Settings(object):

    def __init__(self):
        self.host = DEFAULT_HOST
        self.port = DEFAULT_PORT
        self.client_folder = ''
        self.project_folder = ''
        self.scan_live_repl = True
        self.repl_timeout = REPL_TIMEOUT
        self.load()

    def load(self):
        try:
            with open(SETTINGS_PATH, 'rb') as stream:
                raw = stream.read()
            data = json.loads(raw.decode('utf-8'))
            self.host = data.get('host', self.host)
            self.port = int(data.get('port', self.port))
            self.client_folder = data.get('client_folder', self.client_folder)
            self.project_folder = data.get('project_folder', self.project_folder)
            self.scan_live_repl = bool(data.get('scan_live_repl', True))
            self.repl_timeout = float(data.get('repl_timeout', REPL_TIMEOUT))
        except Exception:
            pass

    def save(self):
        data = {'host': self.host,
         'port': self.port,
         'client_folder': self.client_folder,
         'project_folder': self.project_folder,
         'scan_live_repl': self.scan_live_repl,
         'repl_timeout': self.repl_timeout}
        with open(SETTINGS_PATH, 'wb') as stream:
            stream.write(json.dumps(data, indent=2).encode('utf-8'))


class Storage(object):

    def __init__(self, path):
        self.path = path
        self.lock = threading.RLock()
        self.connection = sqlite3.connect(path, check_same_thread=False, timeout=30)
        self.connection.row_factory = sqlite3.Row
        self._batch_depth = 0
        self.create_schema()

    def create_schema(self):
        with self.lock:
            c = self.connection.cursor()
            c.execute('\n                CREATE TABLE IF NOT EXISTS objects (\n                    id INTEGER PRIMARY KEY AUTOINCREMENT,\n                    qualified_name TEXT UNIQUE,\n                    name TEXT,\n                    kind TEXT,\n                    module TEXT,\n                    repr_text TEXT,\n                    doc TEXT,\n                    signature TEXT,\n                    attributes_json TEXT,\n                    source TEXT,\n                    status TEXT,\n                    first_seen TEXT,\n                    updated_at TEXT\n                )\n            ')
            c.execute('\n                CREATE TABLE IF NOT EXISTS themes (\n                    theme_id TEXT PRIMARY KEY,\n                    title TEXT,\n                    description TEXT\n                )\n            ')
            c.execute('\n                CREATE TABLE IF NOT EXISTS object_themes (\n                    object_id INTEGER,\n                    theme_id TEXT,\n                    subtheme_id TEXT,\n                    confidence REAL DEFAULT 0.5,\n                    evidence TEXT,\n                    UNIQUE(object_id, theme_id, subtheme_id)\n                )\n            ')
            c.execute('\n                CREATE TABLE IF NOT EXISTS examples (\n                    id INTEGER PRIMARY KEY AUTOINCREMENT,\n                    object_name TEXT,\n                    code TEXT,\n                    source_file TEXT,\n                    line_number INTEGER,\n                    context TEXT,\n                    evidence_type TEXT,\n                    confidence REAL,\n                    created_at TEXT,\n                    UNIQUE(\n                        object_name, source_file,\n                        line_number, evidence_type\n                    )\n                )\n            ')
            c.execute('\n                CREATE TABLE IF NOT EXISTS relationships (\n                    id INTEGER PRIMARY KEY AUTOINCREMENT,\n                    source_name TEXT,\n                    target_name TEXT,\n                    relation_type TEXT,\n                    evidence TEXT,\n                    source_file TEXT,\n                    line_number INTEGER,\n                    created_at TEXT,\n                    UNIQUE(\n                        source_name, target_name,\n                        relation_type, source_file, line_number\n                    )\n                )\n            ')
            c.execute('\n                CREATE TABLE IF NOT EXISTS source_files (\n                    id INTEGER PRIMARY KEY AUTOINCREMENT,\n                    path TEXT UNIQUE,\n                    file_type TEXT,\n                    size INTEGER,\n                    modified REAL,\n                    sha1 TEXT,\n                    scan_status TEXT,\n                    scanned_at TEXT\n                )\n            ')
            c.execute('\n                CREATE TABLE IF NOT EXISTS scan_state (\n                    key TEXT PRIMARY KEY,\n                    value TEXT,\n                    updated_at TEXT\n                )\n            ')
            c.execute('\n                CREATE TABLE IF NOT EXISTS scan_errors (\n                    id INTEGER PRIMARY KEY AUTOINCREMENT,\n                    category TEXT,\n                    target TEXT,\n                    error TEXT,\n                    created_at TEXT\n                )\n            ')
            c.execute('\n                CREATE TABLE IF NOT EXISTS annotations (\n                    id INTEGER PRIMARY KEY AUTOINCREMENT,\n                    object_name TEXT,\n                    note TEXT,\n                    created_at TEXT\n                )\n            ')
            c.execute('\n                CREATE INDEX IF NOT EXISTS idx_object_themes_theme\n                ON object_themes(theme_id)\n            ')
            c.execute('\n                CREATE INDEX IF NOT EXISTS idx_relationships_source\n                ON relationships(source_name)\n            ')
            c.execute('\n                CREATE INDEX IF NOT EXISTS idx_relationships_target\n                ON relationships(target_name)\n            ')
            for theme_id, theme in THEMES.items():
                c.execute('\n                    INSERT OR REPLACE INTO themes\n                    (theme_id, title, description)\n                    VALUES (?, ?, ?)\n                ', (theme_id, theme['title'], theme['description']))

            self.connection.commit()

    def _commit_if_needed(self):
        if self._batch_depth == 0:
            self.connection.commit()

    def begin_batch(self):
        self.lock.acquire()
        try:
            if self._batch_depth == 0:
                self.connection.execute('BEGIN')
            self._batch_depth += 1
        except Exception:
            self.lock.release()
            raise

    def end_batch(self, commit = True):
        try:
            if self._batch_depth > 0:
                self._batch_depth -= 1
                if self._batch_depth == 0:
                    if commit:
                        self.connection.commit()
                    else:
                        self.connection.rollback()
        finally:
            self.lock.release()

    def close(self):
        with self.lock:
            self.connection.commit()
            self.connection.close()

    def save_object(self, obj):
        name = obj.get('qualified_name')
        if not name:
            return
        else:
            with self.lock:
                c = self.connection.cursor()
                c.execute('\n                SELECT id, doc, signature, source, status\n                FROM objects\n                WHERE qualified_name=?\n            ', (name,))
                old = c.fetchone()
                if old:
                    object_id = old['id']
                    doc = obj.get('doc') or old['doc']
                    signature = obj.get('signature') or old['signature']
                    sources = set([ x for x in (old['source'] or '').split(';') if x ])
                    sources.update([ x for x in (obj.get('source') or '').split(';') if x ])
                    old_status = old['status']
                    new_status = obj.get('status') or old_status
                    if old_status == 'BOTH_CONFIRMED':
                        new_status = 'BOTH_CONFIRMED'
                    elif old_status == 'RUNTIME_CONFIRMED' and new_status == 'LOCAL':
                        new_status = old_status
                    elif old_status == 'LOCAL' and new_status == 'RUNTIME_CONFIRMED':
                        new_status = 'BOTH_CONFIRMED'
                    c.execute('\n                    UPDATE objects SET\n                        name=?, kind=?, module=?, repr_text=?,\n                        doc=?, signature=?, attributes_json=?,\n                        source=?, status=?, updated_at=?\n                    WHERE id=?\n                ', (obj.get('name', ''),
                     obj.get('kind', ''),
                     obj.get('module', ''),
                     obj.get('repr_text', ''),
                     doc,
                     signature,
                     json_dump(obj.get('attributes', {})),
                     ';'.join(sorted(sources)),
                     new_status,
                     now_string(),
                     object_id))
                else:
                    c.execute('\n                    INSERT INTO objects (\n                        qualified_name, name, kind, module,\n                        repr_text, doc, signature,\n                        attributes_json, source, status,\n                        first_seen, updated_at\n                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)\n                ', (name,
                     obj.get('name', ''),
                     obj.get('kind', ''),
                     obj.get('module', ''),
                     obj.get('repr_text', ''),
                     obj.get('doc', ''),
                     obj.get('signature', ''),
                     json_dump(obj.get('attributes', {})),
                     obj.get('source', ''),
                     obj.get('status', 'LOCAL'),
                     now_string(),
                     now_string()))
                    object_id = c.lastrowid
                self._commit_if_needed()
                return object_id
            return

    def assign_themes(self, object_id, themes, evidence = ''):
        if not object_id:
            return
        with self.lock:
            c = self.connection.cursor()
            for theme_id in themes:
                if theme_id not in THEMES:
                    continue
                subtheme = classify_subtheme(theme_id, evidence) or ''
                c.execute('\n                    INSERT OR IGNORE INTO object_themes\n                    (object_id, theme_id, subtheme_id,\n                     confidence, evidence)\n                    VALUES (?, ?, ?, ?, ?)\n                ', (object_id,
                 theme_id,
                 subtheme,
                 0.55,
                 evidence[:1000]))

            self._commit_if_needed()

    def save_example(self, item):
        with self.lock:
            self.connection.execute('\n                INSERT OR IGNORE INTO examples (\n                    object_name, code, source_file,\n                    line_number, context, evidence_type,\n                    confidence, created_at\n                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)\n            ', (item.get('object_name', ''),
             item.get('code', ''),
             item.get('source_file', ''),
             item.get('line_number', 0),
             item.get('context', ''),
             item.get('evidence_type', 'STATIC'),
             item.get('confidence', 0.5),
             now_string()))
            self._commit_if_needed()

    def save_relationship(self, item):
        with self.lock:
            self.connection.execute('\n                INSERT OR IGNORE INTO relationships (\n                    source_name, target_name, relation_type,\n                    evidence, source_file, line_number, created_at\n                ) VALUES (?, ?, ?, ?, ?, ?, ?)\n            ', (item.get('source_name', ''),
             item.get('target_name', ''),
             item.get('relation_type', ''),
             item.get('evidence', ''),
             item.get('source_file', ''),
             item.get('line_number', 0),
             now_string()))
            self._commit_if_needed()

    def save_source_file(self, item):
        with self.lock:
            self.connection.execute('\n                INSERT OR REPLACE INTO source_files (\n                    path, file_type, size, modified,\n                    sha1, scan_status, scanned_at\n                ) VALUES (?, ?, ?, ?, ?, ?, ?)\n            ', (item['path'],
             item['file_type'],
             item['size'],
             item['modified'],
             item['sha1'],
             item.get('scan_status', 'OK'),
             now_string()))
            self._commit_if_needed()

    def save_error(self, category, target, error):
        with self.lock:
            self.connection.execute('\n                INSERT INTO scan_errors\n                (category, target, error, created_at)\n                VALUES (?, ?, ?, ?)\n            ', (category,
             target,
             to_unicode(error),
             now_string()))
            self._commit_if_needed()

    def get_search_theme_objects(self, search, limit = 500):
        with self.lock:
            c = self.connection.cursor()
            pattern = '%' + search + '%'
            c.execute('\n                SELECT DISTINCT o.*, ot.theme_id\n                FROM objects o\n                LEFT JOIN object_themes ot\n                    ON ot.object_id=o.id\n                LEFT JOIN themes t\n                    ON t.theme_id=ot.theme_id\n                WHERE o.qualified_name LIKE ?\n                   OR o.name LIKE ?\n                   OR o.doc LIKE ?\n                   OR t.title LIKE ?\n                ORDER BY o.qualified_name\n                LIMIT ?\n            ', (pattern,
             pattern,
             pattern,
             pattern,
             int(limit)))
            return c.fetchall()

    def get_objects(self, search = ''):
        with self.lock:
            c = self.connection.cursor()
            if search:
                pattern = '%' + search + '%'
                c.execute('\n                    SELECT DISTINCT o.*\n                    FROM objects o\n                    LEFT JOIN object_themes ot\n                        ON ot.object_id=o.id\n                    LEFT JOIN themes t\n                        ON t.theme_id=ot.theme_id\n                    WHERE o.qualified_name LIKE ?\n                       OR o.name LIKE ?\n                       OR o.doc LIKE ?\n                       OR t.title LIKE ?\n                    ORDER BY o.qualified_name\n                LIMIT 500\n                ', (pattern,
                 pattern,
                 pattern,
                 pattern))
            else:
                c.execute('\n                    SELECT * FROM objects\n                    ORDER BY qualified_name\n                ')
            return c.fetchall()

    def get_theme_objects(self, theme_id):
        with self.lock:
            c = self.connection.cursor()
            c.execute('\n                SELECT DISTINCT o.*\n                FROM objects o\n                JOIN object_themes ot\n                    ON ot.object_id=o.id\n                WHERE ot.theme_id=?\n                ORDER BY o.qualified_name\n            ', (theme_id,))
            return c.fetchall()

    def get_theme_counts(self):
        with self.lock:
            c = self.connection.cursor()
            c.execute('\n                SELECT theme_id, COUNT(DISTINCT object_id)\n                FROM object_themes\n                GROUP BY theme_id\n            ')
            return dict(c.fetchall())

    def get_theme_objects_page(self, theme_id, limit = 300, offset = 0):
        with self.lock:
            c = self.connection.cursor()
            c.execute('\n                SELECT o.*, ot.subtheme_id\n                FROM objects o\n                JOIN object_themes ot ON ot.object_id=o.id\n                WHERE ot.theme_id=?\n                ORDER BY ot.subtheme_id, o.qualified_name\n                LIMIT ? OFFSET ?\n            ', (theme_id, int(limit), int(offset)))
            return c.fetchall()

    def get_object_themes(self, object_id):
        with self.lock:
            c = self.connection.cursor()
            c.execute('\n                SELECT t.title, ot.theme_id,\n                       ot.subtheme_id, ot.confidence,\n                       ot.evidence\n                FROM object_themes ot\n                JOIN themes t ON t.theme_id=ot.theme_id\n                WHERE ot.object_id=?\n                ORDER BY t.title\n            ', (object_id,))
            return c.fetchall()

    def get_relationships(self, name):
        with self.lock:
            c = self.connection.cursor()
            c.execute('\n                SELECT * FROM relationships\n                WHERE source_name=? OR target_name=?\n                ORDER BY relation_type, target_name\n            ', (name, name))
            return c.fetchall()

    def get_examples(self, name):
        with self.lock:
            c = self.connection.cursor()
            c.execute('\n                SELECT * FROM examples\n                WHERE object_name=?\n                ORDER BY source_file, line_number\n            ', (name,))
            return c.fetchall()

    def get_annotations(self, name):
        with self.lock:
            c = self.connection.cursor()
            c.execute('\n                SELECT * FROM annotations\n                WHERE object_name=?\n                ORDER BY created_at\n            ', (name,))
            return c.fetchall()

    def add_annotation(self, name, note):
        with self.lock:
            self.connection.execute('\n                INSERT INTO annotations\n                (object_name, note, created_at)\n                VALUES (?, ?, ?)\n            ', (name, note, now_string()))
            self.connection.commit()

    def get_source_files(self):
        with self.lock:
            c = self.connection.cursor()
            c.execute('SELECT * FROM source_files ORDER BY path')
            return c.fetchall()

    def get_source_file(self, path):
        with self.lock:
            c = self.connection.cursor()
            c.execute('SELECT * FROM source_files WHERE path=?', (path,))
            return c.fetchone()


def ast_node_name(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return ast_node_name(node.value) + '.' + node.attr
    if isinstance(node, ast.Call):
        return ast_node_name(node.func)
    if isinstance(node, ast.Str):
        return repr(node.s)
    try:
        return ast.dump(node)
    except Exception:
        return ''


def parse_python_file(path, root, content):
    result = {'objects': [],
     'relationships': [],
     'examples': [],
     'error': ''}
    try:
        tree = ast.parse(content, filename=path)
    except Exception as exc:
        result['error'] = 'AST parse error: %s' % exc
        return result

    module = relative_module_name(path, root)

    class Visitor(ast.NodeVisitor):

        def __init__(self):
            self.stack = []

        def current_owner(self):
            if self.stack:
                return module + '.' + '.'.join(self.stack)
            return module

        def add_object(self, node, kind):
            qualified = '.'.join([module] + self.stack + [node.name])
            doc = ast.get_docstring(node) or ''
            signature = ''
            if isinstance(node, ast.FunctionDef):
                try:
                    args = node.args
                    names = []
                    for arg in getattr(args, 'args', []):
                        if isinstance(arg, ast.Name):
                            names.append(arg.id)
                        else:
                            names.append(ast_node_name(arg))

                    if getattr(args, 'vararg', None):
                        names.append('*' + args.vararg)
                    if getattr(args, 'kwarg', None):
                        names.append('**' + args.kwarg)
                    signature = '(' + ', '.join(names) + ')'
                except Exception:
                    signature = ''

            obj = {'qualified_name': qualified,
             'name': node.name,
             'kind': kind,
             'module': module,
             'line_number': getattr(node, 'lineno', 0),
             'doc': doc,
             'signature': signature,
             'repr_text': '',
             'attributes': {},
             'source': 'STATIC',
             'status': 'LOCAL'}
            result['objects'].append(obj)
            return qualified

        def visit_ClassDef(self, node):
            qualified = self.add_object(node, 'class')
            for base in node.bases:
                result['relationships'].append({'source_name': qualified,
                 'target_name': ast_node_name(base),
                 'relation_type': 'INHERITS',
                 'evidence': 'Class base',
                 'source_file': path,
                 'line_number': getattr(node, 'lineno', 0)})

            self.stack.append(node.name)
            for child in node.body:
                self.visit(child)

            self.stack.pop()

        def visit_FunctionDef(self, node):
            kind = 'method' if self.stack else 'function'
            qualified = self.add_object(node, kind)
            self.stack.append(node.name)
            for child in node.body:
                self.visit(child)

            self.stack.pop()

        def visit_AsyncFunctionDef(self, node):
            self.visit_FunctionDef(node)

        def visit_Import(self, node):
            for item in node.names:
                result['relationships'].append({'source_name': module,
                 'target_name': item.name,
                 'relation_type': 'IMPORTS',
                 'evidence': 'import',
                 'source_file': path,
                 'line_number': getattr(node, 'lineno', 0)})

        def visit_ImportFrom(self, node):
            result['relationships'].append({'source_name': module,
             'target_name': node.module or '',
             'relation_type': 'IMPORTS',
             'evidence': 'from import',
             'source_file': path,
             'line_number': getattr(node, 'lineno', 0)})

        def visit_Call(self, node):
            target = ast_node_name(node.func)
            if target:
                result['relationships'].append({'source_name': self.current_owner(),
                 'target_name': target,
                 'relation_type': 'CALLS',
                 'evidence': 'AST call',
                 'source_file': path,
                 'line_number': getattr(node, 'lineno', 0)})
            self.generic_visit(node)

    Visitor().visit(tree)
    return result


def parse_xml_file(path, content):
    result = {'objects': [],
     'relationships': [],
     'examples': [],
     'error': ''}
    try:
        root = ET.fromstring(content)
    except Exception as exc:
        result['error'] = 'XML parse error: %s' % exc
        return result

    def walk(element, parent_path):
        tag = to_unicode(element.tag)
        current = parent_path + '/' + tag
        attrs = dict(element.attrib)
        qualified = 'XML:' + current
        result['objects'].append({'qualified_name': qualified,
         'name': tag,
         'kind': 'xml_element',
         'module': path,
         'doc': '',
         'signature': '',
         'repr_text': '',
         'attributes': attrs,
         'source': 'STATIC',
         'status': 'LOCAL'})
        for key, value in attrs.items():
            if value and ('.' in value or '/' in value or '\\' in value):
                result['relationships'].append({'source_name': qualified,
                 'target_name': value,
                 'relation_type': 'REFERENCES',
                 'evidence': 'XML attribute: ' + key,
                 'source_file': path,
                 'line_number': 0})

        for child in list(element):
            walk(child, current)

    walk(root, '')
    return result


def parse_source_job(job):
    """
    Module-level worker function for Windows multiprocessing.
    Only plain strings and tuples are passed to child processes.
    """
    path, root = job
    started_at = time.time()
    result = {'path': path,
     'file_type': os.path.splitext(path)[1].lower(),
     'elapsed': 0.0,
     'worker_pid': os.getpid(),
     'size': 0,
     'modified': 0,
     'sha1': '',
     'objects': [],
     'relationships': [],
     'examples': [],
     'error': ''}
    try:
        stat = os.stat(path)
        result['size'] = stat.st_size
        result['modified'] = stat.st_mtime
        if stat.st_size > MAX_SOURCE_FILE_SIZE:
            result['error'] = 'File too large'
            result['elapsed'] = time.time() - started_at
            return result
        result['sha1'] = sha1_file(path)
        with open(path, 'rb') as stream:
            raw = stream.read()
        try:
            content = raw.decode('utf-8')
        except Exception:
            try:
                content = raw.decode('cp1251')
            except Exception:
                content = raw.decode('latin-1', 'replace')

        ext = result['file_type']
        if ext in ('.py', '.pyw'):
            parsed = parse_python_file(path, root, content)
        elif ext == '.xml':
            parsed = parse_xml_file(path, content)
        else:
            parsed = {'objects': [],
             'relationships': [],
             'examples': [],
             'error': ''}
            for line_number, line in enumerate(content.splitlines(), 1):
                stripped = line.strip()
                if not stripped:
                    continue
                if len(stripped) > 1000:
                    stripped = stripped[:1000]
                if '=' in stripped or '<' in stripped or ':' in stripped:
                    parsed['examples'].append({'object_name': 'FILE:' + path,
                     'code': stripped,
                     'source_file': path,
                     'line_number': line_number,
                     'context': 'Configuration/resource line',
                     'evidence_type': 'CONFIG_LINE',
                     'confidence': 0.35})

        result['objects'] = parsed['objects']
        result['relationships'] = parsed['relationships']
        result['examples'] = parsed['examples']
        result['error'] = parsed['error']
    except Exception:
        result['error'] = traceback.format_exc()

    result['elapsed'] = time.time() - started_at
    return result


class StaticAnalyzer(object):

    def __init__(self, storage, root, stop_event, ui_queue, thematic_store = None, knowledge_store = None, source_kind = 'decompiled_project', covered_vfs_paths = None, force_rescan = False):
        self.storage = storage
        self.root = root
        self.stop_event = stop_event
        self.ui_queue = ui_queue
        self.knowledge_store = knowledge_store
        self.source_kind = source_kind
        self.covered_vfs_paths = set(covered_vfs_paths or [])
        self.force_rescan = bool(force_rescan)
        self.inventory_truncated = False
        self.thematic_store = thematic_store
        if self.thematic_store is None and knowledge_store is None:
            self.thematic_store = ThematicStore(THEMATIC_DB_DIR, THEMES)
        return

    def emit(self, message):
        self.ui_queue.put(('log', message))

    def emit_status(self, stage, detail = u'', completed = 0, total = 0, current_file = u'', elapsed = 0.0, workers = 0, slow_count = 0):
        self.ui_queue.put(('scan_status',
         stage,
         detail,
         completed,
         total,
         current_file,
         elapsed,
         workers,
         slow_count))

    def inventory(self):
        files = []
        self.inventory_truncated = False
        for current, dirs, names in os.walk(self.root):
            if self.stop_event.is_set():
                break
            dirs[:] = [ d for d in dirs if d.lower() not in SKIP_DIRS ]
            for name in names:
                ext = os.path.splitext(name)[1].lower()
                if ext not in SOURCE_EXTENSIONS:
                    continue
                full_path = os.path.join(current, name)
                if self.covered_vfs_paths:
                    try:
                        relative = os.path.relpath(full_path, self.root)
                        relative = relative.replace('\\\\', '/').replace('\\', '/').lstrip('/')
                        candidates = [relative]
                        if relative.lower().startswith('res/'):
                            candidates.append(relative[4:])
                        if relative.lower().startswith('res\\\\'):
                            candidates.append(relative[4:])
                        if any((candidate in self.covered_vfs_paths for candidate in candidates)):
                            continue
                    except Exception:
                        pass

                files.append(full_path)
                if len(files) >= MAX_SOURCE_FILES:
                    self.inventory_truncated = True
                    return files

        return files

    def old_hashes(self):
        if self.knowledge_store is not None:
            return self.knowledge_store.source_hashes(self.source_kind)
        else:
            return self.thematic_store.old_hashes()

    def prune_missing(self, valid_paths):
        if self.knowledge_store is not None:
            return self.knowledge_store.prune_missing(self.source_kind, valid_paths)
        else:
            return self.thematic_store.prune_missing(valid_paths)

    def flush_store(self):
        if self.knowledge_store is not None:
            return
        else:
            if self.thematic_store is not None:
                self.thematic_store.flush()
            return

    def save_result(self, result):
        path = result['path']
        object_themes = {}
        for obj in result['objects']:
            classification_text = obj.get('qualified_name', '') + ' ' + obj.get('doc', '') + ' ' + obj.get('module', '') + ' ' + path
            file_type = result['file_type'].replace('.', '')
            themes = classify_thematic_text(classification_text, file_type)
            object_themes[obj.get('qualified_name', '')] = themes

        if self.knowledge_store is not None:
            self.knowledge_store.save_analysis_result(result, self.source_kind)
        self.storage.begin_batch()
        batch_open = True
        try:
            if result['error']:
                self.storage.save_error('STATIC', path, result['error'])
            for obj in result['objects']:
                object_id = self.storage.save_object(obj)
                themes = object_themes.get(obj.get('qualified_name', ''), ['unclassified'])
                self.storage.assign_themes(object_id, themes, obj.get('qualified_name', '') + ' ' + obj.get('doc', ''))

            for rel in result['relationships']:
                self.storage.save_relationship(rel)

            for example in result['examples']:
                self.storage.save_example(example)

            self.storage.save_source_file({'path': path,
             'file_type': result['file_type'],
             'size': result['size'],
             'modified': result['modified'],
             'sha1': result['sha1'],
             'scan_status': 'ERROR' if result['error'] else 'OK'})
            batch_open = False
            self.storage.end_batch(True)
        except Exception:
            if batch_open:
                self.storage.end_batch(False)
            raise

        return

    def scan(self):
        if not self.root or not os.path.isdir(self.root):
            self.emit(u'Project folder is not selected.')
            return
        else:
            scan_started = time.time()
            self.emit_status(u'Inventory', u'Searching project files', 0, 0)
            files = self.inventory()
            if self.stop_event.is_set():
                return
            self.emit_status(u'Preparing database', u'Loading checksums', 0, len(files))
            old = self.old_hashes()
            jobs = []
            hash_started = time.time()
            last_hash_update = hash_started
            for index, path in enumerate(files, 1):
                if self.stop_event.is_set():
                    break
                try:
                    digest = sha1_file(path)
                    if not self.force_rescan and old.get(path) == digest:
                        pass
                    else:
                        jobs.append((path, self.root))
                except Exception:
                    jobs.append((path, self.root))

                now = time.time()
                if index % 25 == 0 or now - last_hash_update >= 1.0:
                    self.emit_status(u'Checking for changes', u'Comparing file SHA1 hashes', index, len(files), path, now - hash_started)
                    last_hash_update = now

            self.emit(u'Files found: %d. New or changed: %d.' % (len(files), len(jobs)))
            self.emit_status(u'Ready for analysis', u'New or changed files: %d' % len(jobs), 0, len(jobs), elapsed=time.time() - scan_started)
            if not jobs:
                if self.stop_event.is_set():
                    self.emit(u'Inventory stopped; the database was not cleared.')
                    return
                removed = 0
                if not self.inventory_truncated:
                    removed = self.prune_missing(files)
                self.flush_store()
                self.emit(u'No new or changed files. Removed outdated sources: %d.' % removed)
                if self.inventory_truncated:
                    self.emit(u'Warning: inventory limit of %d files reached; cleanup of missing sources was skipped.' % MAX_SOURCE_FILES)
                return
            try:
                cpu_count = multiprocessing.cpu_count()
            except Exception:
                cpu_count = 2

            worker_count = max(1, cpu_count - 1)
            batch_size = max(4, worker_count * 2)
            pool = None
            completed = 0
            slow_files = []
            slow_file_count = 0
            last_status_update = time.time()
            analysis_started = time.time()
            self.emit_status(u'Parallel Analysis', u'Worker processes started', 0, len(jobs), elapsed=0.0, workers=worker_count)
            try:
                pool = multiprocessing.Pool(processes=worker_count)
                total_batches = (len(jobs) + batch_size - 1) // batch_size
                for batch_number in range(total_batches):
                    if self.stop_event.is_set():
                        break
                    start = batch_number * batch_size
                    batch_jobs = jobs[start:start + batch_size]
                    iterator = pool.imap_unordered(parse_source_job, batch_jobs, chunksize=1)
                    for result in iterator:
                        if self.stop_event.is_set():
                            break
                        save_started = time.time()
                        self.save_result(result)
                        save_elapsed = time.time() - save_started
                        completed += 1
                        file_elapsed = float(result.get('elapsed', 0.0))
                        if file_elapsed >= 2.0:
                            slow_file_count += 1
                            slow_entry = (file_elapsed, result.get('path', u''), result.get('file_type', u''))
                            slow_files.append(slow_entry)
                            slow_files.sort(reverse=True)
                            del slow_files[10:]
                            self.emit(u'Slow file: %.2f s | %s | database write %.2f s' % (file_elapsed, result.get('path', u''), save_elapsed))
                        now = time.time()
                        if completed % 5 == 0 or now - last_status_update >= 1.0 or completed == len(jobs):
                            current_path = result.get('path', u'')
                            self.emit_status(u'Parallel Analysis', u'Last completed file: %.2f s; database write: %.2f s' % (file_elapsed, save_elapsed), completed, len(jobs), current_path, now - analysis_started, worker_count, slow_file_count)
                            self.ui_queue.put(('progress', completed, len(jobs)))
                            last_status_update = now

                    del iterator
                    del batch_jobs

                if self.stop_event.is_set():
                    pool.terminate()
                else:
                    pool.close()
                pool.join()
                if not self.stop_event.is_set() and completed == len(jobs) and not self.inventory_truncated:
                    removed = self.prune_missing(files)
                    if removed:
                        self.emit(u'Removed outdated sources: %d.' % removed)
                elif self.inventory_truncated:
                    self.emit(u'File limit of %d reached; cleanup of missing sources was skipped.' % MAX_SOURCE_FILES)
            except Exception:
                self.storage.save_error('MULTIPROCESSING', self.root, traceback.format_exc())
                if pool:
                    try:
                        pool.terminate()
                        pool.join()
                    except Exception:
                        pass

                self.emit(u'Parallel analysis failed. See the log for details.')

            try:
                self.flush_store()
                self.emit(u'Knowledge JSONL shards updated in: %s' % NEW_KNOWLEDGE_DIR)
            except Exception:
                self.storage.save_error('KNOWLEDGE_STORAGE', NEW_KNOWLEDGE_DIR, traceback.format_exc())
                self.emit(u'Failed to finalize thematic database. See the log for details.')

            self.emit_status(u'Local analysis completed', u'Files processed: %d; slow files (>=2 s): %d' % (completed, slow_file_count), completed, len(jobs), elapsed=time.time() - scan_started, workers=0, slow_count=slow_file_count)
            if slow_files:
                self.emit(u'Slowest files:')
                for duration, path, file_type in slow_files:
                    self.emit(u'  %.2f s | %s | %s' % (duration, file_type, path))

            self.emit(u'Local analysis completed. Files processed: %d.' % completed)
            return


class REPLClient(object):

    def __init__(self, host, port):
        self.host = host
        self.port = int(port)
        self.request_lock = threading.Lock()
        self.counter = 0

    def set_endpoint(self, host, port):
        with self.request_lock:
            self.host = host
            self.port = int(port)

    def _read_header(self, sock, timeout):
        sock.settimeout(timeout)
        data = []
        while True:
            chunk = sock.recv(1)
            if not chunk:
                if data:
                    raise IOError('Connection closed during frame header')
                return None
            if chunk == '\n':
                return ''.join(data)
            data.append(chunk)
            if len(data) > MAX_REPL_HEADER_SIZE:
                raise IOError('REPL frame header too long')

        return None

    def _read_exact(self, sock, size, timeout):
        sock.settimeout(timeout)
        chunks = []
        remaining = size
        while remaining:
            chunk = sock.recv(remaining)
            if not chunk:
                raise IOError('Connection closed during frame payload')
            chunks.append(chunk)
            remaining -= len(chunk)

        return ''.join(chunks)

    def _read_frame(self, sock, timeout):
        header = self._read_header(sock, timeout)
        if header is None:
            return
        else:
            parts = header.split()
            if len(parts) != 3:
                raise IOError('Malformed REPL frame header: %s' % header)
            frame_type, frame_id, size = parts
            frame_id = int(frame_id)
            size = int(size)
            if size < 0 or size > MAX_REPL_RESPONSE_SIZE:
                raise IOError('REPL response frame size limit exceeded')
            payload = self._read_exact(sock, size, timeout)
            return (frame_type, frame_id, payload)

    def _handshake(self, sock, timeout):
        frame = self._read_frame(sock, timeout)
        if frame is None:
            raise IOError('REPL server closed before greeting')
        frame_type, frame_id, payload = frame
        if frame_type != 'HELLO' or frame_id != 0:
            raise IOError('Invalid REPL greeting frame')
        return to_unicode(payload)

    def test_connection(self):
        """Validate TCP connection and consume the complete HELLO frame."""
        with self.request_lock:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(CONNECT_TIMEOUT)
            try:
                sock.connect((self.host, self.port))
                greeting = self._handshake(sock, CONNECT_TIMEOUT)
                return (True, greeting)
            except Exception as exc:
                return (False, to_unicode(exc))
            finally:
                try:
                    sock.close()
                except Exception:
                    pass

    def request(self, command):
        """Send one framed command and read framed RESULT/ERROR/END."""
        with self.request_lock:
            self.counter += 1
            request_id = self.counter
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(CONNECT_TIMEOUT)
            try:
                sock.connect((self.host, self.port))
                self._handshake(sock, CONNECT_TIMEOUT)
                payload = command.encode('utf-8')
                if len(payload) > MAX_REPL_COMMAND_SIZE:
                    raise IOError('REPL command exceeds configured size limit')
                header = 'COMMAND %d %d\n' % (request_id, len(payload))
                sock.sendall(header + payload)
                deadline = time.time() + REPL_TIMEOUT
                response_parts = []
                error_parts = []
                while time.time() < deadline:
                    timeout = max(0.1, deadline - time.time())
                    frame = self._read_frame(sock, timeout)
                    if frame is None:
                        raise IOError('REPL disconnected before END frame')
                    frame_type, response_id, body = frame
                    if response_id != request_id:
                        continue
                    if frame_type == 'RESULT':
                        response_parts.append(body)
                    elif frame_type == 'ERROR':
                        error_parts.append(body)
                    else:
                        if frame_type == 'END':
                            if body:
                                raise IOError('END frame unexpectedly contains data')
                            if error_parts:
                                raise IOError(to_unicode(''.join(error_parts))[:4000])
                            return ''.join(response_parts)
                        raise IOError('Unexpected REPL response frame: %s' % frame_type)

                raise socket.timeout('REPL response timeout')
            finally:
                try:
                    sock.close()
                except Exception:
                    pass

        return


class LiveScanner(threading.Thread):
    """
    Deep, read-only runtime inventory.
    
    The scanner never invokes discovered game functions or properties.
    It inventories loaded modules, class dictionaries, function metadata,
    inheritance, module references and shallow instance attribute names.
    Potentially sensitive instance values are never collected.
    """
    GAME_MODULE_PREFIXES = ('bigworld',
     'resmgr',
     'gui',
     'avatar',
     'vehicle',
     'battle',
     'account',
     'items',
     'helpers',
     'messenger',
     'arena',
     'client',
     'player',
     'constants',
     'soundgroups',
     'tutorial',
     'bootcamp',
     'white_tiger',
     'battle_royale',
     'hangar',
     'crew',
     'quests',
     'dossiers',
     'inventory',
     'vehicles',
     'equipment')
    SENSITIVE_NAME_PARTS = ('password',
     'passwd',
     'token',
     'secret',
     'credential',
     'cookie',
     'session',
     'auth',
     'accountid',
     'playername',
     'username',
     'email')

    def __init__(self, storage, client, stop_event, ui_queue, thematic_store = None, knowledge_store = None, full_scan = False):
        threading.Thread.__init__(self)
        self.daemon = True
        self.storage = storage
        self.client = client
        self.stop_event = stop_event
        self.ui_queue = ui_queue
        self.thematic_store = thematic_store
        self.knowledge_store = knowledge_store
        self.full_scan = bool(full_scan)
        self.markdown_store = MarkdownKnowledgeStore(os.path.join(NEW_KNOWLEDGE_DIR, 'documentation', 'Runtime_Markdown'), THEMES)
        self.vfs_files = set()
        self.modules_seen = 0
        self.modules_deep_scanned = 0
        self.objects_saved = 0
        self.relationships_saved = 0
        self.errors = 0
        self.vfs_inspected_sections = set()
        self.runtime_inspected_modules = {}

    def _checkpoint_path(self, name):
        directory = os.path.join(self.markdown_store.root, 'checkpoints')
        if not os.path.isdir(directory):
            os.makedirs(directory)
        return os.path.join(directory, name)

    def _read_checkpoint(self, name, default_value):
        path = self._checkpoint_path(name)
        try:
            with open(path, 'rb') as stream:
                return json.loads(stream.read().decode('utf-8'))
        except Exception:
            return default_value

    def _write_checkpoint(self, name, payload):
        path = self._checkpoint_path(name)
        temporary = path + '.tmp'
        with open(temporary, 'wb') as stream:
            stream.write(json.dumps(payload, ensure_ascii=True, sort_keys=True).encode('utf-8'))
            stream.flush()
        if os.path.exists(path):
            os.remove(path)
        os.rename(temporary, path)

    def _load_runtime_checkpoints(self):
        vfs_data = self._read_checkpoint('vfs_resources.json', {'inspected': []})
        self.vfs_inspected_sections = set((_text(item).strip('/') for item in vfs_data.get('inspected', []) if item))
        module_data = self._read_checkpoint('runtime_modules.json', {'inspected': {}})
        self.runtime_inspected_modules = dict(module_data.get('inspected', {}))
        if self.full_scan:
            self.vfs_inspected_sections = set()
            self.runtime_inspected_modules = {}
            self._write_runtime_checkpoints()

    def _write_runtime_checkpoints(self):
        self._write_checkpoint('vfs_resources.json', {'version': 1,
         'inspected': sorted(self.vfs_inspected_sections),
         'updated_at': now_string()})
        self._write_checkpoint('runtime_modules.json', {'version': 1,
         'inspected': self.runtime_inspected_modules,
         'updated_at': now_string()})

    def emit(self, message):
        self.ui_queue.put(('log', message))

    def emit_status(self, stage, detail = u'', completed = 0, total = 0, current_file = u'', elapsed = 0.0, workers = 0, slow_count = 0):
        self.ui_queue.put(('scan_status',
         stage,
         detail,
         completed,
         total,
         current_file,
         elapsed,
         workers,
         slow_count))

    def _remote_exec(self, script):
        command = 'exec(%r)' % script
        response = self.client.request(command)
        return self._decode_json_response(response)

    def _decode_json_response(self, response):
        text = to_unicode(response).strip()
        if not text:
            raise ValueError('Empty JSON response from REPL')
        try:
            return json.loads(text)
        except Exception:
            pass

        for line in reversed(text.splitlines()):
            line = line.strip()
            if not line:
                continue
            try:
                return json.loads(line)
            except Exception:
                continue

        raise ValueError('REPL did not return valid JSON: %s' % text[:500])

    def _get_module_inventory(self):
        script = '\nimport sys, types, json\n_rows = []\n_seen = set()\n_truncated = False\n_prefixes = %s\n_limit = %d\nfor _name, _module in list(sys.modules.items()):\n    try:\n        if isinstance(_name, unicode):\n            _name = _name.encode("utf-8", "replace")\n        else:\n            _name = str(_name)\n    except Exception:\n        continue\n    if not _name or _name in _seen:\n        continue\n    _seen.add(_name)\n    try:\n        _path = getattr(_module, "__file__", "") or ""\n    except Exception:\n        _path = ""\n    try:\n        if isinstance(_path, unicode):\n            _path_text = _path.encode("utf-8", "replace")\n        else:\n            _path_text = str(_path)\n    except Exception:\n        _path_text = ""\n    _lower_path = _path_text.lower()\n    _lower_name = _name.lower()\n    _game = (\n        "scripts" in _lower_path or\n        "res/scripts" in _lower_path or\n        any(_lower_name == p or _lower_name.startswith(p + ".") or\n            _lower_name.startswith(p + "_") for p in _prefixes) or\n        _lower_name in ("bigworld", "resmgr", "math", "keys", "gui")\n    )\n    _rows.append({\n        "name": _name,\n        "path": _path_text[:1000],\n        "game": bool(_game)\n    })\n    if len(_rows) >= _limit:\n        _truncated = True\n        break\n_rows.sort(key=lambda x: x["name"].lower())\nprint(json.dumps({\n    "modules": _rows,\n    "truncated": _truncated\n}, ensure_ascii=True))\n' % (repr(list(self.GAME_MODULE_PREFIXES)), int(MAX_REPL_MODULES))
        return self._remote_exec(script)

    def _build_module_scan_script(self, module_names):
        script = '\nimport sys, types, json\n_names = %s\n_max_objects = %d\n_sensitive = %s\n_output = []\n\ndef _safe_text(value, limit):\n    try:\n        if value is None:\n            return ""\n        if isinstance(value, unicode):\n            result = value\n        else:\n            result = unicode(value, "utf-8", "replace")\n        return result[:limit]\n    except Exception:\n        try:\n            return str(value)[:limit]\n        except Exception:\n            return "<unavailable>"\n\ndef _type_name(value):\n    try:\n        cls = type(value)\n        module_name = getattr(cls, "__module__", "") or ""\n        name = getattr(cls, "__name__", "") or str(cls)\n        return _safe_text(module_name + "." + name, 300)\n    except Exception:\n        return "unknown"\n\ndef _safe_doc(value):\n    try:\n        return _safe_text(getattr(value, "__doc__", "") or "", 2000)\n    except Exception:\n        return ""\n\ndef _safe_signature(value):\n    try:\n        target = getattr(value, "im_func", value)\n        code = getattr(target, "func_code", None)\n        if code is None:\n            code = getattr(target, "__code__", None)\n        if code is None:\n            return ""\n        names = list(code.co_varnames[:code.co_argcount])\n        flags = code.co_flags\n        pos = code.co_argcount\n        if flags & 4 and len(code.co_varnames) > pos:\n            names.append("*" + code.co_varnames[pos])\n            pos += 1\n        if flags & 8 and len(code.co_varnames) > pos:\n            names.append("**" + code.co_varnames[pos])\n        defaults = getattr(target, "func_defaults", None)\n        if defaults:\n            count = min(len(defaults), len(names))\n            start = len(names) - count\n            for index in range(start, len(names)):\n                names[index] += "=" + _safe_text(defaults[index], 80)\n        return "(" + ", ".join(names) + ")"\n    except Exception:\n        return ""\n\ndef _add(rows, qualified, name, kind, module_name, doc="", signature="",\n         repr_text="", attributes=None):\n    if len(rows) >= _max_objects:\n        return\n    rows.append({\n        "qualified_name": _safe_text(qualified, 1000),\n        "name": _safe_text(name, 300),\n        "kind": kind,\n        "module": _safe_text(module_name, 500),\n        "doc": _safe_text(doc, 2000),\n        "signature": _safe_text(signature, 1000),\n        "repr_text": _safe_text(repr_text, 500),\n        "attributes": attributes or {},\n        "source": "REPL",\n        "status": "RUNTIME_CONFIRMED"\n    })\n\ndef _is_class(value):\n    try:\n        return isinstance(value, type) or isinstance(value, types.ClassType)\n    except Exception:\n        return isinstance(value, type)\n\ndef _is_function(value):\n    allowed = [\n        types.FunctionType, types.BuiltinFunctionType,\n        types.BuiltinMethodType\n    ]\n    try:\n        allowed.append(types.MethodType)\n    except Exception:\n        pass\n    try:\n        allowed.append(types.UnboundMethodType)\n    except Exception:\n        pass\n    try:\n        return isinstance(value, tuple(allowed))\n    except Exception:\n        return False\n\ndef _is_sensitive(name):\n    lower = str(name).lower()\n    return any(part in lower for part in _sensitive)\n\nfor _module_name in _names:\n    _module = sys.modules.get(_module_name)\n    if _module is None:\n        continue\n    try:\n        _namespace = vars(_module)\n    except Exception:\n        _namespace = {}\n    _rows = []\n    _rels = []\n    _module_path = _safe_text(_namespace.get("__file__", ""), 1000)\n    _module_doc = _safe_doc(_module)\n    _module_attrs = sorted([\n        str(key) for key in _namespace.keys()\n        if not str(key).startswith("__")\n    ])[:300]\n    _add(\n        _rows, _module_name, _module_name, "module",\n        _module_name, _module_doc, "",\n        _module_path,\n        {"attribute_names": _module_attrs,\n         "attribute_count": len(_namespace)}\n    )\n\n    for _key, _value in list(_namespace.items()):\n        if str(_key).startswith("__") or _key == "__builtins__":\n            continue\n        _qualified = _module_name + "." + str(_key)\n        if isinstance(_value, types.ModuleType):\n            _target = _safe_text(getattr(_value, "__name__", _key), 500)\n            _rels.append({\n                "source_name": _module_name,\n                "target_name": _target,\n                "relation_type": "IMPORTS",\n                "evidence": "Runtime module namespace reference",\n                "source_file": "REPL",\n                "line_number": 0\n            })\n            continue\n\n        if _is_class(_value):\n            _bases = []\n            try:\n                for _base in getattr(_value, "__bases__", ()):\n                    _base_name = getattr(_base, "__module__", "") + "." + \\\n                                 getattr(_base, "__name__", str(_base))\n                    _bases.append(_safe_text(_base_name, 500))\n                    _rels.append({\n                        "source_name": _qualified,\n                        "target_name": _base_name,\n                        "relation_type": "INHERITS",\n                        "evidence": "Runtime class __bases__",\n                        "source_file": "REPL",\n                        "line_number": 0\n                    })\n            except Exception:\n                pass\n            try:\n                _class_dict = vars(_value)\n            except Exception:\n                _class_dict = {}\n            _class_attrs = sorted([\n                str(key) for key in _class_dict.keys()\n                if not str(key).startswith("__")\n            ])[:300]\n            _add(\n                _rows, _qualified, _key, "class",\n                _module_name, _safe_doc(_value), "",\n                "", {"bases": _bases, "attribute_names": _class_attrs,\n                     "attribute_count": len(_class_dict)}\n            )\n\n            for _member_name, _member in list(_class_dict.items()):\n                if str(_member_name).startswith("__"):\n                    continue\n                if isinstance(_member, staticmethod) or isinstance(_member, classmethod):\n                    try:\n                        _member = _member.__get__(None, _value)\n                    except Exception:\n                        continue\n                _member_qname = _qualified + "." + str(_member_name)\n                if _is_function(_member) or callable(_member):\n                    _add(\n                        _rows, _member_qname, _member_name, "method",\n                        _module_name, _safe_doc(_member),\n                        _safe_signature(_member), "",\n                        {"owner_class": _qualified}\n                    )\n                    _rels.append({\n                        "source_name": _qualified,\n                        "target_name": _member_qname,\n                        "relation_type": "DECLARES_METHOD",\n                        "evidence": "Runtime class dictionary",\n                        "source_file": "REPL",\n                        "line_number": 0\n                    })\n                elif isinstance(_member, property):\n                    _add(\n                        _rows, _member_qname, _member_name, "property",\n                        _module_name, _safe_doc(_member), "", "",\n                        {"owner_class": _qualified,\n                         "has_getter": bool(_member.fget),\n                         "has_setter": bool(_member.fset),\n                         "has_deleter": bool(_member.fdel)}\n                    )\n                    _rels.append({\n                        "source_name": _qualified,\n                        "target_name": _member_qname,\n                        "relation_type": "DECLARES_PROPERTY",\n                        "evidence": "Runtime property descriptor",\n                        "source_file": "REPL",\n                        "line_number": 0\n                    })\n            continue\n\n        if _is_function(_value) or callable(_value):\n            _add(\n                _rows, _qualified, _key, "function",\n                _module_name, _safe_doc(_value),\n                _safe_signature(_value), "",\n                {"callable": True}\n            )\n            continue\n\n        if isinstance(_value, (str, int, float, bool, type(None))):\n            _simple_repr = _safe_text(_value, 200)\n            _add(\n                _rows, _qualified, _key, "constant",\n                _module_name, "", "", _simple_repr,\n                {"value_type": _type_name(_value)}\n            )\n            continue\n\n        # Inspect only an already-present module global instance. Do not\n        # invoke properties, methods, descriptors or custom repr functions.\n        _value_type = _type_name(_value)\n        if _value_type.startswith(("builtins.", "__builtin__.", "exceptions.")):\n            continue\n        try:\n            _instance_dict = object.__getattribute__(_value, "__dict__")\n        except Exception:\n            _instance_dict = None\n        if isinstance(_instance_dict, dict):\n            _names = []\n            for _attr_name, _attr_value in list(_instance_dict.items()):\n                if _is_sensitive(_attr_name):\n                    continue\n                _names.append({\n                    "name": _safe_text(_attr_name, 200),\n                    "type": _type_name(_attr_value)\n                })\n                if len(_names) >= 100:\n                    break\n            _add(\n                _rows, _qualified, _key, "runtime_instance",\n                _module_name, "", "", "",\n                {"class": _value_type,\n                 "attribute_names": _names,\n                 "attribute_count": len(_instance_dict)}\n            )\n            _rels.append({\n                "source_name": _module_name,\n                "target_name": _value_type,\n                "relation_type": "EXPOSES_RUNTIME_INSTANCE",\n                "evidence": "Instance found in module global namespace",\n                "source_file": "REPL",\n                "line_number": 0\n            })\n\n    # Explicitly allow one known read-only BigWorld accessor.\n    # This is the only discovered callable invoked by the runtime scanner.\n    if _module_name == "BigWorld":\n        _player_getter = _namespace.get("player")\n        if callable(_player_getter):\n            try:\n                _player = _player_getter()\n                if _player is not None:\n                    _player_class = type(_player)\n                    _player_type = _type_name(_player)\n                    _player_attrs = []\n                    try:\n                        _player_dict = object.__getattribute__(_player, "__dict__")\n                    except Exception:\n                        _player_dict = {}\n                    if isinstance(_player_dict, dict):\n                        for _attr_name, _attr_value in list(_player_dict.items()):\n                            if _is_sensitive(_attr_name):\n                                continue\n                            _player_attrs.append({\n                                "name": _safe_text(_attr_name, 200),\n                                "type": _type_name(_attr_value)\n                            })\n                            if len(_player_attrs) >= 100:\n                                break\n                    _player_qname = "BigWorld.player()"\n                    _add(\n                        _rows, _player_qname, "player()", "runtime_object",\n                        "BigWorld", "", "", "",\n                        {"class": _player_type,\n                         "attribute_names": _player_attrs,\n                         "attribute_count": len(_player_dict)\n                         if isinstance(_player_dict, dict) else 0}\n                    )\n                    _rels.append({\n                        "source_name": "BigWorld",\n                        "target_name": _player_type,\n                        "relation_type": "INSTANCE_OF",\n                        "evidence": "Explicit read-only BigWorld.player() accessor",\n                        "source_file": "REPL",\n                        "line_number": 0\n                    })\n                    try:\n                        _player_class_dict = vars(_player_class)\n                    except Exception:\n                        _player_class_dict = {}\n                    for _member_name, _member in list(_player_class_dict.items()):\n                        if str(_member_name).startswith("__"):\n                            continue\n                        if isinstance(_member, staticmethod) or isinstance(_member, classmethod):\n                            try:\n                                _member = _member.__get__(None, _player_class)\n                            except Exception:\n                                continue\n                        if _is_function(_member) or callable(_member):\n                            _member_qname = _player_type + "." + str(_member_name)\n                            _add(\n                                _rows, _member_qname, _member_name, "runtime_method",\n                                "BigWorld", _safe_doc(_member),\n                                _safe_signature(_member), "",\n                                {"owner_class": _player_type}\n                            )\n            except Exception:\n                pass\n\n    _output.append({\n        "module": _module_name,\n        "path": _module_path,\n        "objects": _rows,\n        "relationships": _rels,\n        "truncated": len(_rows) >= _max_objects\n    })\n\nprint(json.dumps(_output, ensure_ascii=True))\n' % (json.dumps(module_names), int(MAX_REPL_OBJECTS_PER_MODULE), repr(list(self.SENSITIVE_NAME_PARTS)))
        return script

    def _save_batch(self, source_path, file_type, objects, relationships, examples, raw_payload):
        if self.stop_event.is_set():
            return
        else:
            text_payload = json.dumps(raw_payload, ensure_ascii=True, sort_keys=True)
            digest = hashlib.sha1(text_payload.encode('utf-8', 'replace')).hexdigest()
            now = time.time()
            result = {'path': source_path,
             'file_type': file_type,
             'size': len(text_payload),
             'modified': now,
             'sha1': digest,
             'objects': objects,
             'relationships': relationships,
             'examples': examples,
             'error': ''}
            object_themes = {}
            self.storage.begin_batch()
            try:
                for obj in objects:
                    qname = obj.get('qualified_name', '')
                    classification = qname + ' ' + obj.get('module', '') + ' ' + obj.get('kind', '') + ' ' + obj.get('doc', '') + ' ' + source_path
                    themes = classify_thematic_text(classification, 'py')
                    object_themes[qname] = themes
                    object_id = self.storage.save_object(obj)
                    self.storage.assign_themes(object_id, themes, classification)
                    self.objects_saved += 1

                for rel in relationships:
                    self.storage.save_relationship(rel)
                    self.relationships_saved += 1

                for example in examples:
                    self.storage.save_example(example)

                self.storage.save_source_file({'path': source_path,
                 'file_type': file_type,
                 'size': len(text_payload),
                 'modified': now,
                 'sha1': digest,
                 'scan_status': 'OK'})
            finally:
                self.storage.end_batch()

            if self.thematic_store is not None:
                self.thematic_store.save_result(result, object_themes)
            if self.knowledge_store is not None:
                self.knowledge_store.save_analysis_result(result, 'runtime_repl')
            self.markdown_store.save_batch(source_path, objects, relationships, object_themes)
            return

    def _save_module_inventory(self, modules):
        batch_size = 200
        for start in range(0, len(modules), batch_size):
            if self.stop_event.is_set():
                return
            batch = modules[start:start + batch_size]
            objects = []
            relationships = []
            for item in batch:
                name = item.get('name', '')
                if not name:
                    continue
                qname = 'runtime.modules.' + name
                objects.append({'qualified_name': qname,
                 'name': name,
                 'kind': 'loaded_module',
                 'module': name,
                 'doc': 'Module present in sys.modules at scan time.',
                 'signature': '',
                 'repr_text': item.get('path', ''),
                 'attributes': {'module_path': item.get('path', ''),
                                'game_module': bool(item.get('game'))},
                 'source': 'REPL',
                 'status': 'RUNTIME_CONFIRMED'})
                relationships.append({'source_name': 'runtime.modules',
                 'target_name': name,
                 'relation_type': 'LOADED_MODULE',
                 'evidence': 'sys.modules inventory',
                 'source_file': 'REPL',
                 'line_number': 0})

            self._save_batch('REPL://module-index/batch-%05d' % (start // batch_size), '.py', objects, relationships, [], {'modules': batch})

    def _save_module_result(self, item):
        module_name = item.get('module', '')
        if not module_name:
            return
        objects = item.get('objects', [])
        relationships = item.get('relationships', [])
        for rel in relationships:
            rel['source_file'] = 'REPL://module/' + module_name

        for obj in objects:
            obj['source_file'] = 'REPL://module/' + module_name

        examples = [{'object_name': module_name,
          'code': 'Runtime introspection; no discovered callable was invoked.',
          'source_file': 'REPL://module/' + module_name,
          'line_number': 0,
          'context': 'Objects: %d; relationships: %d; truncated: %s' % (len(objects), len(relationships), bool(item.get('truncated'))),
          'evidence_type': 'RUNTIME_INVENTORY',
          'confidence': 1.0}]
        self._save_batch('REPL://module/' + module_name, '.py', objects, relationships, examples, item)

    def _build_vfs_directory_script(self, directory, inspected_paths = None):
        """Build one small, read-only ResMgr inventory job."""
        return '\nimport json, os\n_result = {"directory": %s, "entries": [], "sections": [], "error": ""}\n_skip_paths = set(%s)\ntry:\n    import ResMgr\nexcept Exception as _exc:\n    _result["error"] = "ResMgr import failed: " + str(_exc)\n    print(json.dumps(_result, ensure_ascii=True))\nelse:\n    _path = %s\n    try:\n        _raw = ResMgr.readDirectory(_path)\n        _items = []\n        if isinstance(_raw, (list, tuple)):\n            for _part in _raw:\n                if isinstance(_part, (list, tuple)):\n                    _items.extend(list(_part))\n                else:\n                    _items.append(_part)\n        elif _raw:\n            _items = [_raw]\n        _seen = set()\n        _files = []\n        for _entry in _items:\n            try:\n                if isinstance(_entry, unicode):\n                    _name = _entry\n                else:\n                    _name = unicode(_entry, "utf-8", "replace")\n            except Exception:\n                _name = str(_entry)\n            _name = _name.strip().replace("\\\\\\\\", "/")\n            if not _name or _name in _seen:\n                continue\n            _seen.add(_name)\n            _clean_name = _name.strip("/")\n            _base = _path.rstrip("/")\n            if _base and (_clean_name == _base or _clean_name.startswith(_base + "/")):\n                _full = _clean_name\n            else:\n                _full = (_base + "/" if _base else "") + _clean_name\n            try:\n                _is_dir = bool(ResMgr.isDir(_full))\n            except Exception:\n                _is_dir = _name.endswith("/")\n            try:\n                _is_file = bool(ResMgr.isFile(_full))\n            except Exception:\n                _is_file = not _is_dir\n            _ext = os.path.splitext(_name)[1].lower()\n            _kind = "directory" if _is_dir else ("file" if _is_file else "unknown")\n            _result["entries"].append({\n                "name": _name, "path": _full, "kind": _kind,\n                "extension": _ext\n            })\n            if (_is_file and _full not in _skip_paths and\n                    _ext in (".xml", ".gui", ".def", ".json", ".visual", ".model")):\n                _files.append(_full)\n            if len(_result["entries"]) >= %d:\n                break\n\n        def _safe_value(_section):\n            try:\n                _method = getattr(_section, "asString", None)\n                _value = _method() if callable(_method) else _method\n                if _value is None:\n                    return ""\n                if isinstance(_value, unicode):\n                    return _value[:500]\n                return unicode(_value, "utf-8", "replace")[:500]\n            except Exception:\n                return ""\n\n        def _walk(_section, _prefix, _depth, _out, _budget):\n            if _depth > 5 or _budget[0] <= 0:\n                return\n            try:\n                _keys = list(_section.keys())\n            except Exception:\n                _keys = []\n            for _key in _keys:\n                if _budget[0] <= 0:\n                    break\n                try:\n                    _key_text = unicode(_key)\n                    _child = _section.child(_key)\n                except Exception:\n                    continue\n                _child_path = _prefix + "/" + _key_text\n                _value = _safe_value(_child)\n                if _value:\n                    _out.append({"path": _child_path, "value": _value})\n                    _budget[0] -= 1\n                _walk(_child, _child_path, _depth + 1, _out, _budget)\n\n        for _file_path in _files[:%d]:\n            _section_result = {"path": _file_path, "nodes": [], "error": ""}\n            try:\n                _section = ResMgr.openSection(_file_path)\n                if _section is None:\n                    _section_result["error"] = "openSection returned None"\n                else:\n                    _walk(_section, "", 0, _section_result["nodes"], [%d])\n            except Exception as _exc:\n                _section_result["error"] = str(_exc)[:1000]\n            _result["sections"].append(_section_result)\n    except Exception as _exc:\n        _result["error"] = str(_exc)[:2000]\nprint(json.dumps(_result, ensure_ascii=True))\n' % (repr(_text(directory)),
         repr(list(inspected_paths or [])),
         repr(_text(directory)),
         int(MAX_REPL_VFS_ENTRIES_PER_DIRECTORY),
         int(MAX_REPL_VFS_SECTIONS_PER_DIRECTORY),
         int(MAX_REPL_VFS_SECTION_NODES))

    def _run_vfs_research(self, force_full = False):
        """Breadth-first, one-directory-at-a-time VFS research."""
        roots = ['scripts',
         'gui',
         'maps',
         'vehicles',
         'content',
         'particles',
         'objects',
         'spaces',
         'text',
         'audio',
         'fonts',
         'system',
         'shaders',
         'environment',
         'flora',
         'res_mods',
         'mods',
         'res/packages']
        state_dir = os.path.join(self.markdown_store.root, 'vfs')
        if not os.path.isdir(state_dir):
            os.makedirs(state_dir)
        state_path = os.path.join(state_dir, 'scan_state.json')
        completed_paths = []
        pending = list(roots)
        self._load_runtime_checkpoints()
        try:
            with open(state_path, 'rb') as state_stream:
                saved_state = json.loads(state_stream.read().decode('utf-8'))
            completed_paths = saved_state.get('completed', [])
            saved_pending = saved_state.get('pending', [])
            if force_full:
                completed_paths = []
                pending = list(roots)
                self.vfs_inspected_sections = set()
                self.runtime_inspected_modules = {}
                self._write_runtime_checkpoints()
                self.emit(u'REPL: Full Scan is rebuilding the VFS inventory.')
            elif saved_state.get('status') == 'complete':
                completed_paths = []
                pending = list(roots)
            elif saved_pending:
                pending = saved_pending
                self.emit(u'REPL: resuming saved VFS research queue.')
        except Exception:
            pass

        completed_set = set(completed_paths)
        pending = [ path for path in pending if path not in completed_set ]
        queued = set(completed_paths + pending)
        completed = len(completed_paths)
        failures = 0

        def _save_vfs_state(status):
            payload = {'status': status,
             'completed': completed_paths,
             'pending': pending,
             'inspected_sections': sorted(self.vfs_inspected_sections),
             'updated_at': now_string()}
            temporary = state_path + '.tmp'
            with open(temporary, 'wb') as state_stream:
                state_stream.write(json.dumps(payload, ensure_ascii=True, sort_keys=True).encode('utf-8'))
                state_stream.flush()
            if os.path.exists(state_path):
                os.remove(state_path)
            os.rename(temporary, state_path)

        self.emit(u'REPL: starting bounded ResMgr VFS inventory; one directory per request.')
        while pending and not self.stop_event.is_set():
            if completed >= MAX_REPL_VFS_DIRECTORIES:
                self.emit(u'REPL: VFS directory limit reached (%d); remaining paths were not inspected.' % MAX_REPL_VFS_DIRECTORIES)
                break
            directory = pending.pop(0)
            try:
                directory_prefix = directory.rstrip('/') + '/'
                directory_inspected = [ path for path in self.vfs_inspected_sections if path.startswith(directory_prefix) and '/' not in path[len(directory_prefix):] ]
                result = self._remote_exec(self._build_vfs_directory_script(directory, directory_inspected))
                if not isinstance(result, dict):
                    raise ValueError('Unexpected ResMgr directory response')
                entries = result.get('entries', [])
                sections = result.get('sections', [])
                error = result.get('error', '')
                for item in entries:
                    if item.get('kind') == 'directory':
                        child = _text(item.get('path', '')).strip('/')
                        if child and child not in queued:
                            queued.add(child)
                            pending.append(child)

                for section in sections:
                    if not section.get('error') and section.get('path'):
                        section_path = _text(section.get('path')).strip('/')
                        self.vfs_files.add(section_path)
                        self.vfs_inspected_sections.add(section_path)

                self._write_runtime_checkpoints()
                self.markdown_store.save_vfs_directory(directory, entries, sections, error)
                if error:
                    failures += 1
                completed += 1
                completed_paths.append(directory)
                _save_vfs_state('running')
            except Exception:
                failures += 1
                error_text = to_unicode(traceback.format_exc())[-1500:]
                self.markdown_store.save_vfs_directory(directory, [], [], error_text)
                completed += 1
                completed_paths.append(directory)
                _save_vfs_state('running')
                self.emit(u'REPL: VFS directory failed: %s \u2014 %s' % (directory, error_text[-300:]))

            if completed % 25 == 0:
                self.emit_status(u'REPL: ResMgr VFS inventory', u'Directories: %d; queued: %d; errors: %d' % (completed, len(pending), failures), completed, min(MAX_REPL_VFS_DIRECTORIES, completed + len(pending)), current_file=directory, elapsed=0.0, workers=1, slow_count=failures)
            time.sleep(REPL_PAUSE_SECONDS)

        _save_vfs_state('stopped' if self.stop_event.is_set() else ('limit_reached' if pending else 'complete'))
        self.emit(u'REPL: VFS inventory ended. Directories: %d; not yet processed: %d; errors: %d.' % (completed, len(pending), failures))

    def run(self):
        started = time.time()
        if self.stop_event.is_set():
            return
        else:
            self.emit(u'REPL: beginning client-side research jobs...')
            try:
                self._run_vfs_research(self.full_scan)
                if self.stop_event.is_set():
                    self.emit(u'REPL: stopped after VFS research stage.')
                    return
                self.emit(u'REPL: retrieving the list of loaded client modules...')
                inventory = self._get_module_inventory()
                if not isinstance(inventory, dict):
                    raise ValueError('Unexpected module inventory format')
                modules = inventory.get('modules', [])[:MAX_REPL_MODULES]
                inventory_truncated = bool(inventory.get('truncated'))
                self.modules_seen = len(modules)
                self._save_module_inventory(modules)
                if inventory_truncated:
                    self.errors += 1
                    self.storage.save_error('REPL_LIMIT', 'sys.modules', 'Loaded module inventory reached MAX_REPL_MODULES=%d.' % MAX_REPL_MODULES)
                    self.emit(u'WARNING: REPL module list limit reached (%d).' % MAX_REPL_MODULES)
                game_modules = [ item.get('name') for item in modules if item.get('game') and item.get('name') ]
                game_modules = sorted(set(game_modules))
                pending_modules = []
                for module_name in game_modules:
                    module_path = ''
                    for module_item in modules:
                        if module_item.get('name') == module_name:
                            module_path = _text(module_item.get('path', ''))
                            break

                    if self.full_scan or self.runtime_inspected_modules.get(module_name) != module_path:
                        pending_modules.append(module_name)

                game_modules = pending_modules
                self.emit(u'REPL: modules discovered: %d; client modules selected for deep inspection: %d; already inspected and skipped: %d.' % (len(modules), len(game_modules), max(0, len([ item for item in modules if item.get('game') ]) - len(game_modules))))
                total_batches = (len(game_modules) + MAX_REPL_BATCH - 1) // MAX_REPL_BATCH
                for batch_index in range(total_batches):
                    if self.stop_event.is_set():
                        break
                    start = batch_index * MAX_REPL_BATCH
                    batch = game_modules[start:start + MAX_REPL_BATCH]
                    script = self._build_module_scan_script(batch)
                    try:
                        results = self._remote_exec(script)
                        if not isinstance(results, list):
                            raise ValueError('Unexpected deep-scan response')
                    except Exception:
                        self.emit(u'REPL: module batch failed; retrying one by one: %s' % to_unicode(batch))
                        results = []
                        for module_name in batch:
                            if self.stop_event.is_set():
                                break
                            try:
                                single = self._remote_exec(self._build_module_scan_script([module_name]))
                                if not isinstance(single, list):
                                    raise ValueError('Unexpected single-module response')
                                results.extend(single)
                            except Exception:
                                self.errors += 1
                                self.storage.save_error('REPL_MODULE', module_name, traceback.format_exc())

                    for item in results:
                        if self.stop_event.is_set():
                            break
                        try:
                            self._save_module_result(item)
                            module_name = item.get('module', '')
                            if module_name:
                                module_path = ''
                                for module_item in modules:
                                    if module_item.get('name') == module_name:
                                        module_path = _text(module_item.get('path', ''))
                                        break

                                self.runtime_inspected_modules[module_name] = module_path
                                self._write_runtime_checkpoints()
                            self.modules_deep_scanned += 1
                            if item.get('truncated'):
                                self.errors += 1
                                self.storage.save_error('REPL_LIMIT', item.get('module', 'unknown'), 'Module reached MAX_REPL_OBJECTS_PER_MODULE=%d.' % MAX_REPL_OBJECTS_PER_MODULE)
                        except Exception:
                            self.errors += 1
                            self.storage.save_error('REPL_MODULE', item.get('module', 'unknown'), traceback.format_exc())

                    completed = min(start + len(batch), len(game_modules))
                    self.emit_status(u'REPL: deep inspection', u'Modules: %d / %d; objects: %d; relationships: %d; errors: %d' % (completed,
                     len(game_modules),
                     self.objects_saved,
                     self.relationships_saved,
                     self.errors), completed, len(game_modules), current_file=batch[-1] if batch else u'', elapsed=time.time() - started, workers=1, slow_count=self.errors)
                    if batch_index % 5 == 0:
                        self.emit(u'REPL: processed %d / %d modules.' % (completed, len(game_modules)))
                    time.sleep(REPL_PAUSE_SECONDS)

                if self.thematic_store is not None:
                    self.thematic_store.flush()
                if self.stop_event.is_set():
                    self.emit(u'REPL: inspection stopped by user.')
                else:
                    self.emit(u'REPL: inspection completed. Loaded modules: %d; inspected in detail: %d; objects: %d; relationships: %d; errors: %d.' % (self.modules_seen,
                     self.modules_deep_scanned,
                     self.objects_saved,
                     self.relationships_saved,
                     self.errors))
            except Exception:
                self.errors += 1
                self.storage.save_error('REPL', 'runtime_inventory', traceback.format_exc())
                self.emit(u'REPL inspection error: %s' % to_unicode(traceback.format_exc()[-1200:]))
            finally:
                try:
                    if self.thematic_store is not None:
                        self.thematic_store.flush()
                except Exception:
                    pass

            return


def export_docx(storage, output_dir):
    try:
        from docx import Document
    except Exception:
        raise RuntimeError('python-docx is not installed. Install with: pip install python-docx')

    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
    doc = Document()
    doc.add_heading('WoT API Knowledge Base', 0)
    doc.add_paragraph('Generated: ' + now_string())
    doc.add_heading('Thematic index', level=1)
    for theme_id, theme in THEMES.items():
        objects = storage.get_theme_objects(theme_id)
        doc.add_heading(theme['title'], level=2)
        doc.add_paragraph(theme['description'])
        doc.add_paragraph('Objects: %d' % len(objects))
        for obj in objects:
            doc.add_paragraph(obj['qualified_name'], style='List Bullet')

    doc.add_page_break()
    doc.add_heading('Object index', level=1)
    objects = storage.get_objects()
    for obj in objects:
        doc.add_heading(obj['qualified_name'], level=2)
        doc.add_paragraph('Type: %s' % obj['kind'])
        if obj['doc']:
            doc.add_paragraph(obj['doc'])
        if obj['signature']:
            doc.add_paragraph('Signature: ' + obj['signature'])
        doc.add_paragraph('Themes:')
        for theme in storage.get_object_themes(obj['id']):
            doc.add_paragraph(theme['title'] + ' / ' + (theme['subtheme_id'] or 'Other'), style='List Bullet')

        relationships = storage.get_relationships(obj['qualified_name'])
        if relationships:
            doc.add_paragraph('Relationships:')
            for rel in relationships:
                doc.add_paragraph('%s -> %s [%s]' % (rel['source_name'], rel['target_name'], rel['relation_type']), style='List Bullet')

    path = os.path.join(output_dir, 'WoT_API_Knowledge_Base.docx')
    doc.save(path)
    return path


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as stream:
        while True:
            data = stream.read(1048576)
            if not data:
                break
            digest.update(data)

    return digest.hexdigest()


def export_research_package(storage, destination, max_part_size = 90 * 1024 * 1024, theme_ids = None, group_title = u'All Topics', group_key = 'all'):
    """
    Export portable JSONL knowledge in small ZIP64 parts.
    
    The SQLite database is never copied into this package. Entities
    are stored once, while theme files refer to their object IDs.
    """
    if not os.path.isdir(destination):
        os.makedirs(destination)
    stamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    package_dir = os.path.join(destination, 'Research_Package_' + re.sub('[^a-zA-Z0-9_-]+', '_', str(group_key)) + '_' + stamp)
    suffix = 1
    while os.path.exists(package_dir):
        package_dir = os.path.join(destination, 'Research_Package_%s_%d' % (stamp, suffix))
        suffix += 1

    os.makedirs(package_dir)
    temp_dir = tempfile.mkdtemp(prefix='wot_api_package_')
    parts_dir = os.path.join(package_dir, 'parts')
    os.makedirs(parts_dir)
    package_parts = []
    checksums = {}
    try:
        raw_dir = os.path.join(temp_dir, 'knowledge')
        os.makedirs(raw_dir)
        export_thematic_jsonl(THEMATIC_DB_DIR, raw_dir)
        if theme_ids is not None:
            filtered_dir = os.path.join(temp_dir, 'selected_knowledge')
            filter_thematic_export(raw_dir, filtered_dir, theme_ids, group_title)
            shutil.rmtree(raw_dir, ignore_errors=True)
            raw_dir = filtered_dir
        jsonl_files = []
        for root, dirs, files in os.walk(raw_dir):
            dirs.sort()
            for filename in sorted(files):
                if filename.lower().endswith('.jsonl'):
                    full_path = os.path.join(root, filename)
                    relative = os.path.relpath(full_path, raw_dir).replace('\\', '/')
                    jsonl_files.append((full_path, relative))

        part_number = 0
        for source_path, relative_path in jsonl_files:
            source_stem = os.path.splitext(relative_path.replace('/', '_'))[0]
            chunk_index = 0
            chunk_path = None
            chunk_stream = None
            chunk_size = 0
            chunk_records = 0

            def finish_chunk():
                state = {'archive': None,
                 'member': None}
                if chunk_stream is None:
                    return state
                else:
                    chunk_stream.close()
                    archive_name = '%s_%04d.zip' % (source_stem, chunk_index)
                    archive_path = os.path.join(parts_dir, archive_name)
                    member_name = '%s/%s.part%04d.jsonl' % (os.path.dirname(relative_path).replace('\\', '/') or '.', os.path.splitext(os.path.basename(relative_path))[0], chunk_index)
                    member_name = member_name.replace('./', '')
                    with zipfile.ZipFile(archive_path, 'w', zipfile.ZIP_DEFLATED, allowZip64=True) as archive:
                        archive.write(chunk_path, member_name)
                    digest = sha256_file(archive_path)
                    archive_size = os.path.getsize(archive_path)
                    package_parts.append({'file': 'parts/' + archive_name,
                     'source': relative_path,
                     'member': member_name,
                     'records': chunk_records,
                     'uncompressed_bytes': chunk_size,
                     'archive_bytes': archive_size,
                     'sha256': digest})
                    checksums['parts/' + archive_name] = digest
                    try:
                        os.remove(chunk_path)
                    except Exception:
                        pass

                    state['archive'] = archive_name
                    state['member'] = member_name
                    return state

            with open(source_path, 'rb') as source:
                while True:
                    line = source.readline()
                    if not line:
                        break
                    if chunk_stream is not None and chunk_size and chunk_size + len(line) > max_part_size:
                        finish_chunk()
                        chunk_index += 1
                        chunk_stream = None
                        chunk_path = None
                        chunk_size = 0
                        chunk_records = 0
                    if chunk_stream is None:
                        chunk_path = os.path.join(temp_dir, 'chunk_%06d.jsonl' % part_number)
                        part_number += 1
                        chunk_stream = open(chunk_path, 'wb')
                    chunk_stream.write(line)
                    chunk_size += len(line)
                    chunk_records += 1

            if chunk_stream is not None:
                finish_chunk()

        manifest_path = os.path.join(raw_dir, 'manifest.json')
        with open(manifest_path, 'rb') as stream:
            manifest = json.loads(stream.read().decode('utf-8'))
        manifest['package_format'] = 'wot-api-research-package-parts-v1'
        manifest['package_created_at'] = now_string()
        manifest['package_part_target_bytes'] = max_part_size
        manifest['package_part_count'] = len(package_parts)
        manifest['package_parts'] = package_parts
        with open(os.path.join(package_dir, 'manifest.json'), 'wb') as stream:
            stream.write(json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True).encode('utf-8'))
        with open(os.path.join(package_dir, 'checksums.json'), 'wb') as stream:
            stream.write(json.dumps(checksums, indent=2, sort_keys=True).encode('utf-8'))
        readme = 'WoT API Browser - Research Package\n==================================\n\nThis package contains portable JSONL knowledge data.\nThe local SQLite database is NOT included or modified.\n\nmanifest.json describes the data and all archive parts.\nchecksums.json contains SHA-256 checksums for each part.\nparts/*.zip contains small ZIP64 archives with JSONL chunks.\n\nUpload manifest.json and the required files from parts/ to share the collected knowledge.\n'
        with open(os.path.join(package_dir, 'README.txt'), 'wb') as stream:
            stream.write(readme.encode('utf-8'))
        return package_dir
    except Exception:
        shutil.rmtree(package_dir, ignore_errors=True)
        raise
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)

    return


class MarkdownKnowledgeStore(object):
    """Incremental thematic Markdown store for live REPL discoveries."""

    def __init__(self, root, themes):
        self.root, self.themes = root, themes
        self.lock = threading.RLock()
        if not os.path.isdir(root):
            os.makedirs(root)
        lines = [u'# World of Tanks - New REPL Knowledge Base',
         u'',
         u'Markdown is the primary store. Data is written during scanning.',
         u'Runtime VFS inventory and selected DataSection values are stored under vfs/.',
         u'Runtime VFS reports: [open the VFS index](vfs/INDEX.md).',
         u'Old databases and previous scan results are not imported.',
         u'',
         u'## Knowledge Base Topics',
         u'']
        for key in sorted(themes.keys()):
            item = themes[key]
            title = _text(item.get('title', key))
            topic_key = _text(key)
            description = _text(item.get('description', ''))
            line = u'- [' + title + u'](' + topic_key + u'/INDEX.md) - ' + description
            lines.append(line)

        lines.extend([u'',
         u'## Evidence Levels',
         u'',
         u'- **CONFIRMED** - discovered directly through the REPL.',
         u'- **OBSERVED** - found, but its purpose is not yet fully understood.',
         u'- **INFERRED** - classification inferred from its name and context.',
         u'- **UNKNOWN** - requires further investigation.',
         u''])
        self._write_lines(os.path.join(root, 'INDEX.md'), lines)

    def _write_lines(self, path, lines):
        safe_lines = [ _text(line) for line in lines ]
        self._atomic(path, u'\n'.join(safe_lines))

    def _atomic(self, path, content):
        folder = os.path.dirname(path)
        if not os.path.isdir(folder):
            os.makedirs(folder)
        unicode_content = _text(content)
        temp = path + '.tmp'
        with open(temp, 'wb') as stream:
            stream.write(unicode_content.encode('utf-8', 'replace'))
            stream.flush()
        if os.path.exists(path):
            os.remove(path)
        os.rename(temp, path)

    def save_batch(self, source_path, objects, relationships, theme_map):
        if not objects:
            return
        module = _text(objects[0].get('module') or objects[0].get('qualified_name') or 'unknown')
        counts = {}
        for obj in objects:
            for key in theme_map.get(_text(obj.get('qualified_name', '')), ['unclassified']):
                counts[key] = counts.get(key, 0) + 1

        ordered = sorted(counts.keys(), key=lambda key: (-counts[key], key))
        primary = ordered[0] if ordered and ordered[0] in self.themes else 'unclassified'
        folder = os.path.join(self.root, primary, 'modules')
        if not os.path.isdir(folder):
            os.makedirs(folder)
        digest = hashlib.sha1(module.encode('utf-8', 'replace')).hexdigest()[:10]
        safe = re.sub('[^A-Za-z0-9_.-]+', '_', module).strip('._')[:90] or 'module'
        filename = safe + '_' + digest + '.md'
        lines = [u'# ' + module,
         u'',
         u'- **Source:** REPL',
         u'- **Source Status:** CONFIRMED',
         u'- **Topic:** ' + _text(self.themes.get(primary, {}).get('title', primary)),
         u'- **Identifier:** ' + _text(source_path),
         u'- **Objects:** ' + _text(len(objects)),
         u'- **Updated:** ' + _text(now_string()),
         u'',
         u'## Objects',
         u'']
        for obj in sorted(objects, key=lambda item: _text(item.get('qualified_name', ''))):
            qname = _text(obj.get('qualified_name') or obj.get('name') or 'unknown')
            lines.extend([u'### ' + qname,
             u'',
             u'- Type: ' + _text(obj.get('kind', 'unknown')),
             u'- Evidence Levels: CONFIRMED'])
            if obj.get('signature'):
                lines.append(u'- Signature: ' + _text(obj.get('signature')))
            if obj.get('repr_text'):
                lines.extend([u'',
                 u'**Representation:**',
                 u'',
                 _text(obj.get('repr_text'))])
            doc = _text(obj.get('doc', '')).strip()
            if doc:
                lines.extend([u'',
                 u'**Documentation:**',
                 u'',
                 doc])
            attrs = obj.get('attributes') or {}
            if attrs:
                lines.extend([u'',
                 u'**Attributes and Metadata (JSON):**',
                 u'',
                 _text(json.dumps(attrs, indent=2, ensure_ascii=True, sort_keys=True))])
            extras = [ self.themes[k].get('title', k) for k in theme_map.get(qname, []) if k in self.themes and k != primary ]
            if extras:
                lines.extend([u'', u'**Additional Topics:** ' + u', '.join([ _text(x) for x in extras ])])
            lines.append(u'')

        if relationships:
            lines.extend([u'## Relationships', u''])
            for rel in relationships:
                lines.append(u'- ' + _text(rel.get('source_name', '')) + u' - **' + _text(rel.get('relation_type', 'RELATED')) + u'** -> ' + _text(rel.get('target_name', '')) + u' (' + _text(rel.get('evidence', '')) + u')')

        with self.lock:
            self._write_lines(os.path.join(folder, filename), lines)
            index = [u'# ' + _text(self.themes.get(primary, {}).get('title', primary)),
             u'',
             _text(self.themes.get(primary, {}).get('description', '')),
             u'',
             u'## Modules',
             u'']
            for name in sorted([ n for n in os.listdir(folder) if n.endswith('.md') ]):
                index.append(u'- [' + _text(name[:-3]) + u'](modules/' + _text(name) + u')')

            self._write_lines(os.path.join(self.root, primary, 'INDEX.md'), index)
            meta = os.path.join(self.root, '_meta')
            if not os.path.isdir(meta):
                os.makedirs(meta)
            self._atomic(os.path.join(meta, 'LAST_UPDATE.txt'), u'Last module: ' + module + u'\nTime: ' + _text(now_string()) + u'\n')

    def save_vfs_directory(self, directory, entries, sections, error = ''):
        """Persist one bounded ResMgr directory job as readable Markdown."""
        vfs_root = os.path.join(self.root, 'vfs')
        if not os.path.isdir(vfs_root):
            os.makedirs(vfs_root)
        digest = hashlib.sha1(_text(directory).encode('utf-8', 'replace')).hexdigest()[:12]
        safe = re.sub('[^A-Za-z0-9_.-]+', '_', _text(directory)).strip('._')[:70] or 'root'
        filename = safe + '_' + digest + '.md'
        lines = [u'# VFS directory: ' + _text(directory),
         u'',
         u'- Source: ResMgr.readDirectory',
         u'- Evidence: CONFIRMED_RUNTIME',
         u'- Updated: ' + _text(now_string()),
         u'- Entries returned: ' + _text(len(entries)),
         u'- Sections inspected: ' + _text(len(sections)),
         u'']
        if error:
            lines.extend([u'## Error',
             u'',
             _text(error)[:2000],
             u''])
        child_dirs = [ x for x in entries if x.get('kind') == 'directory' ]
        files = [ x for x in entries if x.get('kind') != 'directory' ]
        lines.extend([u'## Subdirectories', u''])
        if child_dirs:
            for item in sorted(child_dirs, key=lambda x: _text(x.get('path', ''))):
                lines.append(u'- ' + _text(item.get('path', '')))

        else:
            lines.append(u'- None reported')
        lines.extend([u'', u'## Files and other entries', u''])
        if files:
            for item in sorted(files, key=lambda x: _text(x.get('path', ''))):
                lines.append(u'- ' + _text(item.get('path', '')) + u' \u2014 ' + _text(item.get('kind', 'unknown')) + u' \u2014 ' + _text(item.get('extension', '')))

        else:
            lines.append(u'- None reported')
        if sections:
            lines.extend([u'', u'## Read-only DataSection inspection', u''])
            for section in sections:
                lines.extend([u'### ' + _text(section.get('path', '')), u''])
                if section.get('error'):
                    lines.extend([u'Inspection error: ' + _text(section.get('error'))[:1000], u''])
                nodes = section.get('nodes', [])
                if nodes:
                    for node in nodes:
                        lines.append(_text(node.get('path', '')) + u' = ' + _text(node.get('value', ''))[:500])

                    lines.append(u'')
                else:
                    lines.extend([u'No scalar values returned.', u''])

        lines.extend([u'## Collection limits',
         u'',
         u'- Directory entries are bounded per job.',
         u'- DataSection traversal is read-only and depth/node limited.',
         u'- Binary payloads are not copied into Markdown.',
         u'- Absence from this report does not prove absence from every VFS package.',
         u''])
        with self.lock:
            self._write_lines(os.path.join(vfs_root, filename), lines)
            index_path = os.path.join(vfs_root, 'INDEX.md')
            index_lines = [u'# Runtime VFS inventory',
             u'',
             u'Directory-by-directory inventory collected through ResMgr.',
             u'']
            names = sorted([ n for n in os.listdir(vfs_root) if n.endswith('.md') and n != 'INDEX.md' ])
            for name in names:
                index_lines.append(u'- [' + _text(name[:-3]) + u'](' + _text(name) + u')')

            self._write_lines(index_path, index_lines)
        return os.path.join(vfs_root, filename)


def export_repl_discovery_markdown(storage):
    """Create a readable Markdown mirror of the runtime REPL inventory."""
    output_dir = os.path.join(DATA_DIR, 'REPL_Discovery')
    modules_dir = os.path.join(output_dir, 'modules')
    if not os.path.isdir(modules_dir):
        os.makedirs(modules_dir)
    index = ['# World of Tanks \xe2\x80\x94 Runtime REPL Discovery',
     '',
     'Generated: ' + now_string(),
     '',
     'Source: read-only introspection of the running client through the REPL.',
     'Local project files were not scanned at this stage.',
     'The content reflects only objects available at the time of inspection.',
     '',
     '## Discovered Modules',
     '']
    current_module = None
    module_stream = None
    module_count = 0
    object_count = 0
    with storage.lock:
        cursor = storage.connection.cursor()
        cursor.execute("\n            SELECT qualified_name, name, kind, module, doc, signature,\n                   repr_text, attributes_json, status\n            FROM objects WHERE source='REPL'\n            ORDER BY module, qualified_name\n        ")
        while True:
            rows = cursor.fetchmany(250)
            if not rows:
                break
            for row in rows:
                module_name = row['module'] or '_unknown'
                if module_name != current_module:
                    if module_stream:
                        module_stream.close()
                    current_module = module_name
                    module_count += 1
                    safe = re.sub('[^A-Za-z0-9_.-]+', '_', module_name).strip('._') or 'module'
                    digest = hashlib.sha1(module_name.encode('utf-8', 'replace')).hexdigest()[:10]
                    filename = '%s_%s.md' % (safe[:90], digest)
                    module_stream = open(os.path.join(modules_dir, filename), 'wb')
                    module_stream.write(('# Module: %s\n\n## Discovered Objects\n\n' % module_name).encode('utf-8', 'replace'))
                    index.append('- [%s](modules/%s)' % (module_name, filename))
                object_count += 1
                lines = ['### %s' % (row['qualified_name'] or row['name']),
                 '',
                 '- Type: %s' % (row['kind'] or 'unknown'),
                 '- Module: %s' % (row['module'] or ''),
                 '- Status: %s' % (row['status'] or '')]
                if row['signature']:
                    lines.append('- Signature: `%s`' % row['signature'])
                if row['repr_text']:
                    lines.append('- Representation: `%s`' % row['repr_text'][:500])
                if row['doc']:
                    lines.extend(['',
                     '**Documentation:**',
                     '',
                     row['doc'][:4000]])
                attrs = json_load(row['attributes_json'], {})
                if attrs:
                    lines.extend(['',
                     '**Attributes / Metadata:**',
                     '',
                     '```json',
                     json.dumps(attrs, indent=2, ensure_ascii=False),
                     '```'])
                lines.append('')
                module_stream.write(('\n'.join(lines) + '\n').encode('utf-8', 'replace'))

        if module_stream:
            module_stream.close()
        rel_path = os.path.join(output_dir, 'RELATIONSHIPS.md')
        with open(rel_path, 'wb') as rel_stream:
            rel_stream.write('# Runtime relationships\n\nRelationships discovered from metadata; this is not a complete call trace.\n\n'.encode('utf-8'))
            rel_cursor = storage.connection.cursor()
            rel_cursor.execute("\n                SELECT source_name, target_name, relation_type, evidence\n                FROM relationships WHERE source_file LIKE 'REPL%'\n                ORDER BY source_name, relation_type, target_name\n            ")
            while True:
                rows = rel_cursor.fetchmany(500)
                if not rows:
                    break
                for row in rows:
                    line = '- `%s` \xe2\x80\x94 **%s** \xe2\x86\x92 `%s`' % (row['source_name'], row['relation_type'], row['target_name'])
                    if row['evidence']:
                        line += ' \xe2\x80\x94 ' + row['evidence']
                    rel_stream.write((line + '\n').encode('utf-8', 'replace'))

    index.extend(['',
     '## Summary',
     '',
     '- Modules: %d' % module_count,
     '- Objects: %d' % object_count,
     '',
     '## Limitations',
     '',
     '- Discovered functions and methods are not invoked.',
     '- Signatures may be unavailable for C++ extensions.',
     '- Relationships show only explicitly collected evidence, not every call.',
     '- An undiscovered object does not mean that the subsystem does not exist.',
     ''])
    with open(os.path.join(output_dir, 'INDEX.md'), 'wb') as stream:
        stream.write('\n'.join(index).encode('utf-8', 'replace'))
    return output_dir


class WoTApiBrowser(object):

    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry('1450x900')
        ensure_directories()
        self.settings = Settings()
        self.storage = None
        self.db_loading = False
        self.tree_loading = set()
        self.knowledge_index = KnowledgeSearchIndex(NEW_KNOWLEDGE_DIR)
        self.knowledge_index_ready = os.path.isfile(self.knowledge_index.db_path)
        self.ui_queue = Queue.Queue()
        self.stop_event = threading.Event()
        self.scan_thread = None
        self.scan_local_var = tk.BooleanVar(value=True)
        self.scan_local_files = True
        self.scan_active = False
        self.scan_mode = None
        self.export_active = False
        self.export_thread = None
        self.closing = False
        self.repl_client = REPLClient(self.settings.host, self.settings.port)
        self.repl_connected = False
        self.repl_connecting = False
        self.client_var = tk.StringVar(value=self.settings.client_folder)
        self.project_var = tk.StringVar(value=self.settings.project_folder)
        self.search_var = tk.StringVar()
        self.host_var = tk.StringVar(value=self.settings.host)
        self.port_var = tk.StringVar(value=str(self.settings.port))
        self.status_var = tk.StringVar(value=u'Ready')
        self.progress_var = tk.StringVar(value='')
        self.scan_stage_var = tk.StringVar(value=u'Idle')
        self.scan_detail_var = tk.StringVar(value=u'')
        self.scan_file_var = tk.StringVar(value=u'')
        self.scan_metrics_var = tk.StringVar(value=u'')
        self.tree_items = {}
        self.build_ui()
        self.show_text(u'WoT API Browser is ready.\n\nFull Scan re-examines the client and local fallback sources; Scan resumes from successful checkpoints.\nLive client ResMgr research is primary. Local files are fallback sources.\nResults are stored in the new JSONL knowledge base. A disposable search index is rebuilt after scanning; the legacy SQLite database is not used.')
        self.load_tree()
        self.root.after(100, self.process_queue)
        self.root.protocol('WM_DELETE_WINDOW', self.on_close)
        return

    def build_ui(self):
        paths = ttk.Frame(self.root, padding=(5, 5, 5, 2))
        paths.pack(fill=tk.X)
        ttk.Label(paths, text=u'Game Client Folder:').grid(row=0, column=0, sticky=tk.W, padx=(0, 5), pady=2)
        ttk.Entry(paths, textvariable=self.client_var).grid(row=0, column=1, sticky=tk.EW, padx=5, pady=2)
        ttk.Button(paths, text=u'Browse...', command=self.choose_client).grid(row=0, column=2, sticky=tk.E, padx=(2, 0), pady=2)
        ttk.Label(paths, text=u'Decompiled Project Folder:').grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=2)
        ttk.Entry(paths, textvariable=self.project_var).grid(row=1, column=1, sticky=tk.EW, padx=5, pady=2)
        ttk.Button(paths, text=u'Browse...', command=self.choose_project).grid(row=1, column=2, sticky=tk.E, padx=(2, 0), pady=2)
        paths.columnconfigure(1, weight=1)
        top = ttk.Frame(self.root, padding=5)
        top.pack(fill=tk.X)
        ttk.Checkbutton(top, text=u'Use Decompiled Project as fallback', variable=self.scan_local_var).pack(side=tk.LEFT, padx=(5, 2))
        ttk.Label(top, text=u'REPL:').pack(side=tk.LEFT, padx=(15, 2))
        ttk.Entry(top, textvariable=self.host_var, width=15).pack(side=tk.LEFT)
        ttk.Entry(top, textvariable=self.port_var, width=6).pack(side=tk.LEFT, padx=3)
        self.connect_button = ttk.Button(top, text=u'Connect', command=self.connect_repl)
        self.connect_button.pack(side=tk.LEFT, padx=3)
        self.repl_status_label = ttk.Label(top, text=u'Disconnected')
        self.repl_status_label.pack(side=tk.LEFT, padx=5)
        self.full_scan_button = ttk.Button(top, text=u'Full Scan', command=lambda : self.start_scan('full'))
        self.full_scan_button.pack(side=tk.LEFT, padx=3)
        self.scan_button = ttk.Button(top, text=u'Scan', command=lambda : self.start_scan('incremental'))
        self.scan_button.pack(side=tk.LEFT, padx=3)
        self.stop_button = ttk.Button(top, text=u'Stop Scan', command=self.stop_scan, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT)
        second = ttk.Frame(self.root, padding=5)
        second.pack(fill=tk.X)
        ttk.Label(second, text=u'Search:').pack(side=tk.LEFT)
        search_entry = ttk.Entry(second, textvariable=self.search_var, width=40)
        search_entry.pack(side=tk.LEFT, padx=5)
        self.search_after_id = None
        search_entry.bind('<KeyRelease>', self.schedule_search)
        self.load_db_button = ttk.Button(second, text=u'Rebuild Index', command=self.load_db)
        self.load_db_button.pack(side=tk.LEFT, padx=5)
        ttk.Button(second, text=u'Refresh Tree', command=self.load_tree).pack(side=tk.LEFT, padx=5)
        ttk.Button(second, text=u'Export GitHub Data (legacy)', command=self.export_github_data, state=tk.DISABLED).pack(side=tk.LEFT, padx=5)
        ttk.Button(second, text=u'Export DOCX (legacy)', command=self.export_docx, state=tk.DISABLED).pack(side=tk.LEFT, padx=5)
        self.export_package_button = ttk.Button(second, text=u'Export Research Package (legacy)', command=self.export_package, state=tk.DISABLED)
        self.export_package_button.pack(side=tk.LEFT, padx=5)
        scan_status = ttk.LabelFrame(self.root, text=u'Scan Status', padding=6)
        scan_status.pack(fill=tk.X, padx=5, pady=(0, 4))
        ttk.Label(scan_status, textvariable=self.scan_stage_var, font=('TkDefaultFont', 9, 'bold')).pack(anchor=tk.W)
        ttk.Label(scan_status, textvariable=self.scan_detail_var).pack(anchor=tk.W, pady=(2, 0))
        ttk.Label(scan_status, textvariable=self.scan_file_var).pack(anchor=tk.W, pady=(2, 0))
        ttk.Label(scan_status, textvariable=self.scan_metrics_var).pack(anchor=tk.W, pady=(2, 0))
        self.scan_progressbar = ttk.Progressbar(scan_status, orient=tk.HORIZONTAL, mode='determinate', maximum=100)
        self.scan_progressbar.pack(fill=tk.X, pady=(5, 0))
        main = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        left = ttk.Frame(main)
        right = ttk.Frame(main)
        main.add(left, weight=1)
        main.add(right, weight=3)
        self.tree = ttk.Treeview(left, show='tree', selectmode='browse')
        tree_scroll = ttk.Scrollbar(left, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=tree_scroll.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.bind('<<TreeviewSelect>>', self.on_tree_select)
        self.tree.bind('<<TreeviewOpen>>', self.on_tree_open)
        self.content = tk.Text(right, wrap=tk.WORD, font=('Consolas', 10), undo=False)
        content_scroll = ttk.Scrollbar(right, orient=tk.VERTICAL, command=self.content.yview)
        self.content.configure(yscrollcommand=content_scroll.set)
        self.content.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        content_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.content.bind('<Control-a>', self.select_all)
        self.content.bind('<Control-A>', self.select_all)
        self.content.bind('<Control-c>', self.copy_content)
        self.content.bind('<Control-C>', self.copy_content)
        bottom = ttk.Frame(self.root, padding=5)
        bottom.pack(fill=tk.X)
        ttk.Label(bottom, textvariable=self.status_var).pack(side=tk.LEFT)
        ttk.Label(bottom, textvariable=self.progress_var).pack(side=tk.RIGHT)
        return

    def load_db(self):
        if self.db_loading or self.scan_active:
            return
        self.db_loading = True
        self.knowledge_index_ready = False
        self.load_db_button.configure(state=tk.DISABLED)
        self.status_var.set(u'Building search index from JSONL knowledge shards...')
        worker = threading.Thread(target=self.load_db_worker)
        worker.daemon = True
        worker.start()

    def load_db_worker(self):
        try:
            total = self.knowledge_index.rebuild()
            self.ui_queue.put(('knowledge_index_ready', total, ''))
        except Exception:
            self.ui_queue.put(('knowledge_index_ready', 0, traceback.format_exc()))

    def export_github_data(self):
        if not self.storage:
            tkMessageBox.showinfo(APP_TITLE, u'Load a database first using the Load DB button.')
            return
        destination = tkFileDialog.askdirectory(title=u'Select a folder to export the thematic knowledge base')
        if not destination:
            return
        worker = threading.Thread(target=self.export_github_worker, args=(destination,))
        worker.daemon = True
        worker.start()
        self.status_var.set(u'Exporting thematic data...')

    def export_github_worker(self, destination):
        try:
            export_thematic_jsonl(THEMATIC_DB_DIR, destination)
            self.ui_queue.put(('log', u'GitHub export completed: %s' % destination))
        except Exception:
            self.ui_queue.put(('log', u'Export error: %s' % traceback.format_exc()))

    def connect_repl(self):
        if self.repl_connecting or self.closing:
            return
        try:
            host = self.host_var.get().strip()
            port = int(self.port_var.get())
            if not host:
                raise ValueError('Empty host')
            if port < 1 or port > 65535:
                raise ValueError('Invalid port')
        except Exception as exc:
            tkMessageBox.showerror(APP_TITLE, u'Invalid REPL settings:\n%s' % to_unicode(exc))
            return

        self.settings.host = host
        self.settings.port = port
        self.repl_client.set_endpoint(host, port)
        self.repl_connecting = True
        self.repl_status_label.configure(text=u'Connecting...')
        self.connect_button.configure(state=tk.DISABLED)
        worker = threading.Thread(target=self.repl_connect_worker)
        worker.daemon = True
        worker.start()

    def repl_connect_worker(self):
        success, message = self.repl_client.test_connection()
        self.ui_queue.put(('repl_connection', success, message))

    def update_repl_connection_status(self, success, message):
        self.repl_connecting = False
        self.repl_connected = success
        self.connect_button.configure(state=tk.NORMAL)
        if success:
            self.repl_status_label.configure(text=u'Connected')
            self.status_var.set(u'REPL connected: %s' % message)
        else:
            self.repl_status_label.configure(text=u'Disconnected')
            self.status_var.set(u'REPL error: %s' % message)

    def clear_tree(self):
        for item in self.tree.get_children(''):
            self.tree.delete(item)

        self.tree_items = {}

    def add_tree_item(self, parent, label, kind, data = None):
        item_id = self.tree.insert(parent, tk.END, text=label, open=False)
        self.tree_items[item_id] = {'kind': kind,
         'data': data,
         'label': label}
        return item_id

    def load_tree(self):
        self.clear_tree()
        search = self.search_var.get().strip()
        self.load_runtime_tree()
        if self.knowledge_index_ready:
            if search:
                self.load_knowledge_search_tree(search)
            else:
                self.load_knowledge_tree()
        elif search:
            self.show_text(u'No searchable index exists yet. Click Rebuild Index or run a scan.')
        else:
            self.show_text(u'New JSONL knowledge base. Run Full Scan/Scan or click Rebuild Index. The legacy SQLite database is not required.')

    def _runtime_directory_has_files(self, folder_path):
        if not os.path.isdir(folder_path):
            return False
        for _root, _dirs, files in os.walk(folder_path):
            if files:
                return True

        return False

    def _find_datasection_reports(self):
        vfs_root = os.path.join(NEW_KNOWLEDGE_DIR, 'documentation', 'Runtime_Markdown', 'vfs')
        if not os.path.isdir(vfs_root):
            vfs_root = os.path.join(NEW_KNOWLEDGE_DIR, 'vfs')
        matches = []
        if not os.path.isdir(vfs_root):
            return matches
        for folder, _dirs, names in os.walk(vfs_root):
            for name in names:
                if not name.lower().endswith('.md') or name == 'INDEX.md':
                    continue
                path = os.path.join(folder, name)
                try:
                    with open(path, 'rb') as stream:
                        sample = stream.read(1048576)
                    if '## Read-only DataSection inspection' in sample:
                        matches.append(path)
                except Exception:
                    continue

        return sorted(matches)

    def _add_runtime_category(self, root_id, title, category_path, description, mode = 'folder'):
        if mode in ('folder', 'runtime_modules'):
            if not self._runtime_directory_has_files(category_path):
                return
            data = {'path': category_path,
             'mode': mode,
             'description': description}
        else:
            if not category_path:
                return
            data = {'files': category_path,
             'mode': mode,
             'description': description}
        item_id = self.add_tree_item(root_id, title, 'runtime_category', data)
        self.tree.insert(item_id, tk.END, text=u'Expand to browse...')
        self.tree_items[item_id]['loaded'] = False

    def load_runtime_tree(self):
        root_id = self.add_tree_item('', u'REPL Research', 'runtime_root', NEW_KNOWLEDGE_DIR)
        self.tree_items[root_id]['loaded'] = True
        runtime_docs = os.path.join(NEW_KNOWLEDGE_DIR, 'documentation', 'Runtime_Markdown')
        vfs_root = os.path.join(runtime_docs, 'vfs')
        self._add_runtime_category(root_id, u'VFS Resources', vfs_root, u'Directory inventories collected through ResMgr.readDirectory.')
        datasection_reports = self._find_datasection_reports()
        if datasection_reports:
            self._add_runtime_category(root_id, u'DataSection Reports', datasection_reports, u'Reports containing values read from successfully opened DataSections.', mode='files')
        runtime_markdown = os.path.join(NEW_KNOWLEDGE_DIR, 'documentation', 'Runtime_Markdown')
        self._add_runtime_category(root_id, u'Runtime Modules', runtime_markdown, u'Readable module dossiers grouped by discovered topic.', mode='runtime_modules')
        category_dirs = [(u'Python API Data', 'modules', u'Structured module and API records in JSONL.'),
         (u'Dependencies', 'relationships', u'Recorded relationships between discovered entities.'),
         (u'Raw Research Data', 'raw_data', u'Original bounded payloads retained for later analysis.'),
         (u'Scan Errors and Logs', 'logs', u'Errors and diagnostic records from research jobs.'),
         (u'Scan Checkpoints', 'checkpoints', u'Persistent scan state used by the knowledge store.')]
        for title, dirname, description in category_dirs:
            folder = os.path.join(NEW_KNOWLEDGE_DIR, dirname)
            self._add_runtime_category(root_id, title, folder, description)

        runtime_checkpoints = os.path.join(runtime_markdown, 'checkpoints')
        self._add_runtime_category(root_id, u'Runtime REPL Checkpoints', runtime_checkpoints, u'Per-resource and per-module completion records for incremental REPL research.')
        self.tree.item(root_id, open=True)

    def load_runtime_folder(self, parent_id, folder_path):
        if not os.path.isdir(folder_path):
            return
        try:
            names = sorted(os.listdir(folder_path), key=lambda value: value.lower())
        except Exception as exc:
            self.add_tree_item(parent_id, u'[Unable to list: %s]' % to_unicode(exc), 'info')
            return

        for name in names:
            path = os.path.join(folder_path, name)
            if os.path.isdir(path):
                if not self._runtime_directory_has_files(path):
                    continue
                item_id = self.add_tree_item(parent_id, name, 'runtime_folder', path)
                self.tree.insert(item_id, tk.END, text=u'Expand...')
                self.tree_items[item_id]['loaded'] = False
            else:
                self.add_tree_item(parent_id, name, 'runtime_file', path)

    def load_runtime_category(self, parent_id, data):
        mode = data.get('mode')
        if mode == 'runtime_modules':
            folder_path = data.get('path', '')
            if os.path.isdir(folder_path):
                try:
                    names = sorted(os.listdir(folder_path), key=lambda value: value.lower())
                except Exception:
                    names = []

                for name in names:
                    path = os.path.join(folder_path, name)
                    if name in ('vfs', 'checkpoints', '_meta'):
                        continue
                    if os.path.isdir(path):
                        if not self._runtime_directory_has_files(path):
                            continue
                        item_id = self.add_tree_item(parent_id, name, 'runtime_folder', path)
                        self.tree.insert(item_id, tk.END, text=u'Expand...')
                        self.tree_items[item_id]['loaded'] = False
                    elif name.lower().endswith('.md'):
                        self.add_tree_item(parent_id, name, 'runtime_file', path)

            return
        if mode == 'files':
            for path in data.get('files', []):
                self.add_tree_item(parent_id, os.path.basename(path), 'runtime_file', path)

            return
        folder_path = data.get('path', '')
        if os.path.isdir(folder_path):
            self.load_runtime_folder(parent_id, folder_path)

    def show_runtime_file(self, path):
        try:
            with open(path, 'rb') as stream:
                raw = stream.read(1048577)
            truncated = len(raw) > 1048576
            if truncated:
                raw = raw[:1048576]
            content = to_unicode(raw)
            if truncated:
                content += u'\n\n[Display truncated at 1 MiB. Open the Markdown/JSONL file externally for the complete contents.]'
            self.show_text(u'REPL Research File\n=' * 70 + u'\n\nPath: %s\n\n%s' % (path, content))
        except Exception:
            self.show_text(u'Could not read research file:\n%s\n\n%s' % (path, to_unicode(traceback.format_exc())))

    def load_knowledge_tree(self):
        root_id = self.add_tree_item('', u'Knowledge Base (JSONL)', 'knowledge_root')
        counts = self.knowledge_index.counts()
        labels = [('class', u'Classes'),
         ('function', u'Functions'),
         ('method', u'Methods'),
         ('xml_element', u'XML Elements'),
         ('other', u'Other Entities')]
        for kind, label in labels:
            if kind == 'other':
                count = sum([ v for k, v in counts.items() if k not in ('class', 'function', 'method', 'xml_element') ])
            else:
                count = counts.get(kind, 0)
            if count:
                node = self.add_tree_item(root_id, u'%s (%d)' % (label, count), 'knowledge_kind', kind)
                self.tree.insert(node, tk.END, text=u'Expand to load...')
                self.tree_items[node]['loaded'] = False

        self.tree.item(root_id, open=True)

    def load_knowledge_search_tree(self, query):
        root_id = self.add_tree_item('', u'Knowledge Search Results', 'knowledge_root')
        rows = self.knowledge_index.search(query, limit=500)
        grouped = {}
        for row in rows:
            kind = row['kind'] or 'other'
            grouped.setdefault(kind, []).append(row)

        for kind in sorted(grouped):
            node = self.add_tree_item(root_id, u'%s (%d)' % (kind.title(), len(grouped[kind])), 'knowledge_kind', kind)
            for row in grouped[kind]:
                self.add_tree_item(node, row['qualified_name'], 'knowledge_object', row['id'])

        self.tree.item(root_id, open=True)
        if not rows:
            self.show_text(u'No matches found for: %s' % query)

    def load_knowledge_kind(self, parent_id, kind):
        if kind == 'other':
            candidates = ('xml_element', 'attribute', 'resource', 'entity', 'system', 'constant', 'variable')
            rows = []
            for candidate in candidates:
                rows.extend(self.knowledge_index.search('', kind=candidate, limit=1000))

        else:
            rows = self.knowledge_index.search('', kind=kind, limit=1000)
        for row in rows:
            self.add_tree_item(parent_id, row['qualified_name'], 'knowledge_object', row['id'])

        if len(rows) >= 1000:
            self.add_tree_item(parent_id, u'First 1000 shown. Use Search for additional matches.', 'info')

    def load_thematic_tree(self):
        root_id = self.add_tree_item('', u'Thematic Knowledge Base', 'root')
        counts = self.storage.get_theme_counts()
        for theme_id, theme in THEMES.items():
            count = counts.get(theme_id, 0)
            theme_node = self.add_tree_item(root_id, u'%s (%d)' % (theme['title'], count), 'theme', theme_id)
            self.tree.insert(theme_node, tk.END, text=u'Expand to load...')
            self.tree_items[theme_node]['loaded'] = False

        self.tree.item(root_id, open=True)

    def schedule_search(self, event = None):
        if self.search_after_id:
            try:
                self.root.after_cancel(self.search_after_id)
            except Exception:
                pass

        self.search_after_id = self.root.after(450, self.perform_search)

    def perform_search(self):
        self.search_after_id = None
        if self.db_loading:
            return
        else:
            if self.knowledge_index_ready or self.storage:
                self.load_tree()
            return

    def on_tree_open(self, event = None):
        item_id = self.tree.focus()
        info = self.tree_items.get(item_id, {})
        if not info or info.get('loaded', True):
            return
        kind = info.get('kind')
        self.tree_items[item_id]['loaded'] = True
        children = self.tree.get_children(item_id)
        for child in children:
            self.tree.delete(child)

        if kind == 'theme':
            self.load_theme_children(item_id, info.get('data'))
        elif kind == 'source_root':
            self.load_source_tree(item_id)
        elif kind == 'runtime_folder':
            self.load_runtime_folder(item_id, info.get('data'))
        elif kind == 'runtime_category':
            self.load_runtime_category(item_id, info.get('data'))
        elif kind == 'knowledge_kind':
            self.load_knowledge_kind(item_id, info.get('data'))

    def load_theme_children(self, parent_id, theme_id):
        if not self.storage or not theme_id:
            return
        rows = self.storage.get_theme_objects_page(theme_id, limit=300, offset=0)
        groups = {}
        for row in rows:
            subtheme = row['subtheme_id'] or '_other'
            groups.setdefault(subtheme, []).append(row)

        theme = THEMES.get(theme_id, {})
        for subtheme, objects in sorted(groups.items()):
            if subtheme == '_other':
                label = u'Other Objects'
            else:
                label = theme.get('subthemes', {}).get(subtheme, subtheme)
            group_id = self.add_tree_item(parent_id, u'%s (%d)' % (label, len(objects)), 'subtheme', (theme_id, subtheme))
            for obj in objects:
                self.add_tree_item(group_id, obj['qualified_name'], 'object', obj['qualified_name'])

        if len(rows) >= 300:
            self.add_tree_item(parent_id, u'Showing the first 300 objects. Use search to find the rest.', 'info')

    def load_source_tree(self, source_root = None):
        if source_root is None:
            source_root = self.add_tree_item('', u'Source Files', 'source_root')
        rows = self.storage.get_source_files()
        folders = {}
        for row in rows:
            path = row['path']
            parts = path.replace('\\', '/').split('/')
            current = ''
            for part in parts[:-1]:
                current += '/' + part
                if current not in folders:
                    parent = source_root
                    parent_parts = current.strip('/').split('/')
                    parent_path = ''
                    for parent_part in parent_parts[:-1]:
                        parent_path += '/' + parent_part
                        if parent_path in folders:
                            parent = folders[parent_path]

                    folders[current] = self.add_tree_item(parent, part, 'source_folder', current)

            parent_path = '/' + '/'.join(parts[:-1])
            parent = folders.get(parent_path, source_root)
            self.add_tree_item(parent, parts[-1], 'source_file', path)

        return

    def load_search_tree(self, search):
        root_id = self.add_tree_item('', u'Search Results', 'search_root')
        rows = self.storage.get_search_theme_objects(search, limit=500)
        grouped = {}
        for obj in rows:
            theme_id = obj['theme_id']
            if theme_id:
                grouped.setdefault(theme_id, {})[obj['qualified_name']] = obj

        for theme_id, theme in THEMES.items():
            matched = grouped.get(theme_id, {})
            if not matched:
                continue
            theme_node = self.add_tree_item(root_id, u'%s (%d)' % (theme['title'], len(matched)), 'theme', theme_id)
            for name in sorted(matched):
                self.add_tree_item(theme_node, name, 'object', name)

        self.tree.item(root_id, open=True)

    def show_text(self, text):
        self.content.delete('1.0', tk.END)
        self.content.insert(tk.END, to_unicode(text))

    def on_tree_select(self, event = None):
        selection = self.tree.selection()
        if not selection:
            return
        info = self.tree_items.get(selection[0])
        if not info:
            return
        kind = info['kind']
        data = info['data']
        if kind == 'knowledge_object':
            self.show_knowledge_object(data)
        elif kind == 'knowledge_root':
            self.show_text(u'Knowledge Base\n' + u'=' * 60 + u'\n\nSelect a class, function, method or resource to inspect its signature, documentation, source evidence and relationships.')
        elif kind == 'object':
            self.show_object(data)
        elif kind == 'theme':
            self.show_theme(data)
        elif kind == 'subtheme':
            theme_id, subtheme = data
            self.show_text(u'Thematic Subgroup\n=' * 50 + u'\n\nTopic: %s\nSubgroup: %s\n\nObjects are grouped by discovered evidence and relationships.' % (THEMES[theme_id]['title'], subtheme))
        elif kind == 'source_file':
            self.show_source_file(data)
        elif kind == 'runtime_file':
            self.show_runtime_file(data)
        elif kind in ('runtime_root', 'runtime_folder', 'runtime_category'):
            if kind == 'runtime_category':
                category_data = data or {}
                description = category_data.get('description', '')
                location = category_data.get('path', '')
                if category_data.get('mode') == 'files':
                    count = len(category_data.get('files', []))
                else:
                    count = 0
                    for _folder, _dirs, _files in os.walk(location):
                        count += len(_files)

                self.show_text(u'%s\n' % info.get('label', u'Research Category') + u'=' * 60 + u'\n\n' + to_unicode(description) + u'\n\n' + u'Files available: %d\n' % count + u'Expand this category to browse its contents.')
            else:
                self.show_text(u'REPL Research\n=' * 60 + u'\n\nPrimary-source research results collected from the live World of Tanks client through REPL and ResMgr.\nCategories appear only when corresponding research data exists.')
        elif kind == 'info':
            self.show_text(u'Use the search field to search all items. The tree displays a limited subset of objects.')
        elif kind in ('root', 'source_root', 'search_root', 'source_folder'):
            self.show_text(u'Select a topic or object on the left.')

    def show_knowledge_object(self, record_id):
        row, sources, relations = self.knowledge_index.get_object(record_id)
        if row is None:
            self.show_text(u'Entity not found in the search index.')
            return
        else:
            lines = [row['qualified_name'],
             u'=' * 78,
             u'',
             u'Type: %s' % (row['kind'] or u'unknown'),
             u'Module: %s' % (row['module'] or u'(unknown)'),
             u'Signature / Arguments: %s' % (row['signature'] or u'(not available)'),
             u'Evidence: %s' % (row['evidence'] or u'UNKNOWN'),
             u'',
             u'Runtime Attributes:',
             row['attributes_text'] or u'(No runtime attributes recorded.)',
             u'',
             u'Runtime Representation:',
             row['repr_text'] or u'(No representation recorded.)',
             u'Coverage: %s' % (row['coverage'] or u'FOUND'),
             u'',
             u'Documentation:',
             row['doc'] or u'(No docstring found.)',
             u'',
             u'Source records:']
            for source in sources:
                lines.append(u'- %s | %s | line %s | %s' % (source['source_path'] or u'(unknown path)',
                 source['source_kind'] or u'unknown',
                 source['source_line'] or 0,
                 source['evidence'] or u'UNKNOWN'))

            lines.extend([u'', u'Relationships:'])
            link_positions = []
            if not relations:
                lines.append(u'(No recorded relationships.)')
            for rel in relations:
                relation_line = u'- %s --%s--> %s [%s]' % (rel['source_name'],
                 rel['relation_type'],
                 rel['target_name'],
                 rel['evidence'])
                line_offset = len(u'\n'.join(lines)) + 1
                for candidate in set([_text(rel['source_name']), _text(rel['target_name'])]):
                    if candidate and candidate != row['qualified_name']:
                        position = relation_line.find(candidate)
                        if position >= 0:
                            link_positions.append((line_offset + position, len(candidate), candidate))

                lines.append(relation_line)
                if rel['source_file']:
                    lines.append(u'  %s:%s' % (rel['source_file'], rel['line_number']))

            self.show_text(u'\n'.join(lines))
            for position, length, candidate in link_positions:
                target_id = self.knowledge_index.find_id_by_name(candidate)
                if not target_id:
                    continue
                tag = 'knowledge_link_%d' % len(self.content.tag_names())
                start = '1.0 + %d chars' % position
                end = '1.0 + %d chars' % (position + length)
                self.content.tag_add(tag, start, end)
                self.content.tag_configure(tag, foreground='blue', underline=1)
                self.content.tag_bind(tag, '<Button-1>', lambda event, rid = target_id: self.show_knowledge_object(rid))

            return

    def show_theme(self, theme_id):
        theme = THEMES[theme_id]
        count = self.storage.get_theme_counts().get(theme_id, 0)
        self.show_text(u'%s\n' % theme['title'] + u'=' * 70 + u'\n\n' + theme['description'] + u'\n\n' + u'Object count: %d\n\n' % count + u'Expand a topic in the tree on the left to view the first 300 objects. Use search for the rest.')

    def show_object(self, name):
        with self.storage.lock:
            c = self.storage.connection.cursor()
            c.execute('\n                SELECT * FROM objects\n                WHERE qualified_name=?\n            ', (name,))
            obj = c.fetchone()
        if not obj:
            self.show_text(u'Object not found.')
            return
        lines = [obj['qualified_name'],
         '=' * 80,
         '',
         u'Type: %s' % obj['kind'],
         u'Module: %s' % obj['module'],
         u'Status: %s' % obj['status'],
         u'Source: %s' % obj['source'],
         u'Signature: %s' % obj['signature'],
         '',
         u'Description:',
         obj['doc'] or u'(no description found yet)',
         '',
         u'Knowledge Base Topics:']
        for theme in self.storage.get_object_themes(obj['id']):
            lines.append(u'- %s / %s' % (theme['title'], theme['subtheme_id'] or u'No subgroup'))

        lines.extend(['', u'Relationships:'])
        for rel in self.storage.get_relationships(name):
            lines.append(u'- %s -> %s [%s]' % (rel['source_name'], rel['target_name'], rel['relation_type']))
            if rel['source_file']:
                lines.append(u'  %s:%s' % (rel['source_file'], rel['line_number']))

        lines.extend(['', u'Examples and Evidence:'])
        for example in self.storage.get_examples(name):
            lines.append(u'- %s:%s [%s]' % (example['source_file'], example['line_number'], example['evidence_type']))
            if example['code']:
                lines.append(u'  ' + example['code'])
            if example['context']:
                lines.append(u'  ' + example['context'])

        lines.extend(['', u'Notes:'])
        for note in self.storage.get_annotations(name):
            lines.append(u'- ' + note['note'])

        self.show_text('\n'.join(lines))

    def show_source_file(self, path):
        row = self.storage.get_source_file(path)
        if not row:
            self.show_text(path)
            return
        self.show_text(u'Source File\n=' * 60 + u'\n\nPath: %s\nType: %s\nSize: %s\nSHA1: %s\nStatus: %s\nLast Scan: %s\n' % (row['path'],
         row['file_type'],
         row['size'],
         row['sha1'],
         row['scan_status'],
         row['scanned_at']))

    def select_all(self, event = None):
        self.content.tag_add(tk.SEL, '1.0', tk.END)
        self.content.mark_set(tk.INSERT, '1.0')
        self.content.see(tk.INSERT)
        return 'break'

    def copy_content(self, event = None):
        try:
            selected = self.content.get(tk.SEL_FIRST, tk.SEL_LAST)
        except Exception:
            selected = self.content.get('1.0', tk.END)

        self.root.clipboard_clear()
        self.root.clipboard_append(selected)
        return 'break'

    def choose_client(self):
        path = tkFileDialog.askdirectory(title=u'Select the installed World of Tanks client folder')
        if path:
            self.client_var.set(path)
            self.settings.client_folder = path
            self.settings.save()

    def choose_project(self):
        path = tkFileDialog.askdirectory(title=u'Select the folder containing decompiled .py and readable .xml files')
        if path:
            self.project_var.set(path)
            self.settings.project_folder = path
            self.settings.save()

    def set_scan_controls(self, active):
        self.scan_active = active
        if active:
            self.full_scan_button.configure(state=tk.DISABLED)
            self.scan_button.configure(state=tk.DISABLED)
            self.stop_button.configure(state=tk.NORMAL)
        else:
            self.full_scan_button.configure(state=tk.NORMAL)
            self.scan_button.configure(state=tk.NORMAL)
            self.stop_button.configure(state=tk.DISABLED)
            self.scan_mode = None
        return

    def start_scan(self, mode = 'incremental'):
        if self.scan_active:
            return
        if self.db_loading:
            tkMessageBox.showwarning(APP_TITLE, u'Wait for the knowledge search index rebuild to finish before starting a scan.')
            return
        if mode not in ('full', 'incremental'):
            raise ValueError('Unknown scan mode: %s' % mode)
        if mode == 'full' and os.path.isdir(NEW_KNOWLEDGE_DIR):
            if not tkMessageBox.askyesno(APP_TITLE, u'Full Scan will clear the previous NEW knowledge base (WoT_Client_Knowledge_New), including its JSONL shards, reports, checkpoints and search index, then rebuild it.\n\nThe legacy WoT_Client_Knowledge folder and old SQLite file will be left untouched. Continue?'):
                return
        self.scan_local_files = bool(self.scan_local_var.get())
        client_root = self.client_var.get().strip()
        project_root = self.project_var.get().strip()
        if client_root and not os.path.isdir(client_root):
            tkMessageBox.showwarning(APP_TITLE, u'The selected Game Client Folder does not exist.')
            return
        if self.scan_local_files and (not project_root or not os.path.isdir(project_root)):
            tkMessageBox.showwarning(APP_TITLE, u'Analyze local files is enabled, but the Decompiled Project Folder is not valid.')
            return
        if not self.repl_connected and not client_root and not (self.scan_local_files and project_root):
            tkMessageBox.showwarning(APP_TITLE, u'Connect to the running WoT client through REPL, or select a local fallback folder.')
            return
        self.settings.client_folder = client_root
        self.settings.project_folder = project_root
        try:
            self.settings.host = self.host_var.get().strip()
            self.settings.port = int(self.port_var.get())
            if self.settings.port < 1 or self.settings.port > 65535:
                raise ValueError('Invalid REPL port')
        except Exception as exc:
            tkMessageBox.showerror(APP_TITLE, u'Invalid connection settings: %s' % to_unicode(exc))
            return

        self.settings.save()
        self.repl_client.set_endpoint(self.settings.host, self.settings.port)
        self.scan_mode = mode
        if mode == 'full':
            self.knowledge_index_ready = False
            self.clear_tree()
            self.show_text(u'Full Scan is rebuilding the new knowledge base from scratch. The old legacy knowledge folder is not modified.')
        self.stop_event.clear()
        self.set_scan_controls(True)
        self.status_var.set(u'Starting %s...' % (u'Full Scan' if mode == 'full' else u'Scan'))
        self.progress_var.set('')
        self.scan_stage_var.set(u'Preparing new knowledge base')
        self.scan_detail_var.set(u'Client: %s | Decompiled project: %s | Runtime REPL: %s' % (u'selected' if client_root else u'not selected', u'enabled' if self.scan_local_files else u'disabled', u'connected' if self.repl_connected else u'not connected'))
        self.scan_file_var.set(u'')
        self.scan_metrics_var.set(u'')
        self.scan_progressbar['value'] = 0
        self.scan_thread = threading.Thread(target=self.scan_coordinator, args=(mode,))
        self.scan_thread.daemon = True
        self.scan_thread.start()

    def stop_scan(self):
        if not self.scan_active:
            return
        self.stop_event.set()
        self.status_var.set(u'Stopping. The current operation may finish first.')

    def scan_coordinator(self, mode = 'incremental'):
        """
        Runtime-first research. Full mode forces local re-analysis;
        incremental mode reuses successful source hashes and checkpoints.
        Local folders remain fallback sources only.
        """
        force_full = mode == 'full'
        knowledge = None
        scan_status = 'failed'
        try:
            if force_full and os.path.isdir(NEW_KNOWLEDGE_DIR):
                shutil.rmtree(NEW_KNOWLEDGE_DIR)
            knowledge = KnowledgeV2Store(NEW_KNOWLEDGE_DIR)
            self.scan_adapter = KnowledgeScanAdapter(knowledge)
            knowledge.flush('scanning', {'scan_mode': mode,
             'force_full': force_full,
             'client_folder': self.settings.client_folder,
             'project_folder': self.settings.project_folder,
             'runtime_repl': bool(self.repl_connected)})
            knowledge.write_checkpoint({'status': 'running',
             'stage': 'runtime_research',
             'scan_mode': mode,
             'client_folder': self.settings.client_folder,
             'project_folder': self.settings.project_folder})
            covered_vfs_paths = set()
            if not self.stop_event.is_set() and self.repl_connected:
                self.ui_queue.put(('scan_status', u'Runtime Discovery', u'Primary source: live client ResMgr VFS; local folders are fallback only', 0, 0, u'', 0.0, 1, 0))
                repl_worker = LiveScanner(self.scan_adapter, self.repl_client, self.stop_event, self.ui_queue, None, knowledge, force_full)
                repl_worker.start()
                repl_worker.join()
                covered_vfs_paths = set(repl_worker.vfs_files)
                self.ui_queue.put(('log', u'Runtime VFS inventory completed. %d file paths were confirmed through ResMgr; local fallback will skip matching paths.' % len(covered_vfs_paths)))
            else:
                self.ui_queue.put(('log', u'REPL is not connected. Local folders will be used as fallback sources for this run.'))
            roots = []
            if self.settings.client_folder and os.path.isdir(self.settings.client_folder):
                roots.append((self.settings.client_folder, 'game_client_folder'))
            if self.scan_local_files and self.settings.project_folder:
                roots.append((self.settings.project_folder, 'decompiled_project'))
            for source_root, source_kind in roots:
                if self.stop_event.is_set():
                    break
                self.ui_queue.put(('log', u'Starting fallback source scan: %s (%s). ResMgr-covered paths will be skipped.' % (source_kind, source_root)))
                self.run_static_scan(source_root, source_kind, None, knowledge, covered_vfs_paths, force_full)

            if self.stop_event.is_set():
                scan_status = 'paused'
                knowledge.write_checkpoint({'status': 'stopped',
                 'stage': 'interrupted',
                 'note': 'Completed runtime and fallback shards are preserved'})
                self.ui_queue.put(('log', u'Scan stopped. Completed runtime results, fallback shards and checkpoints were preserved.'))
            else:
                scan_status = 'complete'
                knowledge.write_checkpoint({'status': 'complete',
                 'stage': 'finished',
                 'runtime_vfs_paths': len(covered_vfs_paths)})
                self.ui_queue.put(('log', u'Runtime-first knowledge scan completed: %s' % NEW_KNOWLEDGE_DIR))
        except Exception:
            error_text = traceback.format_exc()
            log_message(error_text)
            if knowledge is not None:
                try:
                    knowledge.write_checkpoint({'status': 'error',
                     'error': error_text[-4000:]})
                except Exception:
                    pass

            self.ui_queue.put(('log', u'New scan failed: %s' % to_unicode(error_text[-1600:])))
        finally:
            if knowledge is not None:
                try:
                    knowledge.flush(scan_status, {'last_scan_status': scan_status})
                except Exception:
                    pass

            self.ui_queue.put(('scan_finished',))

        return

    def run_static_scan(self, source_root, source_kind, thematic_store = None, knowledge_store = None, covered_vfs_paths = None, force_rescan = False):
        analyzer = StaticAnalyzer(self.scan_adapter, source_root, self.stop_event, self.ui_queue, thematic_store, knowledge_store, source_kind, covered_vfs_paths, force_rescan)
        analyzer.scan()

    def export_docx(self):
        destination = tkFileDialog.askdirectory(title=u'DOCX Output Folder')
        if not destination:
            return
        try:
            path = export_docx(self.storage, destination)
            tkMessageBox.showinfo(APP_TITLE, u'DOCX created:\n%s' % path)
        except Exception as exc:
            tkMessageBox.showerror(APP_TITLE, to_unicode(exc))

    def export_package(self):
        if not self.storage:
            tkMessageBox.showinfo(APP_TITLE, u'Load a database first using the Load DB button.')
            return
        if self.scan_active:
            tkMessageBox.showwarning(APP_TITLE, u'Wait for scanning to finish before exporting.')
            return
        if self.export_active:
            return
        self.show_export_package_dialog()

    def show_export_package_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title(u'Mod Research Plan')
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.geometry('720x520')
        frame = ttk.Frame(dialog, padding=10)
        frame.pack(fill=tk.BOTH, expand=True)
        ttk.Label(frame, text=u'Select research areas (you can choose more than one):').pack(anchor=tk.W)
        list_frame = ttk.Frame(frame)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=8)
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL)
        profile_list = tk.Listbox(list_frame, selectmode=tk.EXTENDED, height=12, exportselection=False)
        profile_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        profile_list.configure(yscrollcommand=scrollbar.set)
        scrollbar.configure(command=profile_list.yview)
        profile_ids = sorted(MOD_RESEARCH_PROFILES.keys(), key=lambda key: MOD_RESEARCH_PROFILES[key]['title'].lower())
        for profile_id in profile_ids:
            profile_list.insert(tk.END, MOD_RESEARCH_PROFILES[profile_id]['title'])

        focus_text = tk.Text(frame, height=5, wrap=tk.WORD)
        focus_text.pack(fill=tk.X, pady=(0, 8))
        focus_text.configure(state=tk.DISABLED)

        def show_focus(event = None):
            selections = profile_list.curselection()
            text_value = u''
            if selections:
                selected_profiles = [ profile_ids[int(index)] for index in selections ]
                text_value = u'\n'.join([ MOD_RESEARCH_PROFILES[key]['focus'] for key in selected_profiles ])
            focus_text.configure(state=tk.NORMAL)
            focus_text.delete('1.0', tk.END)
            focus_text.insert(tk.END, text_value)
            focus_text.configure(state=tk.DISABLED)

        profile_list.bind('<<ListboxSelect>>', show_focus)
        ttk.Label(frame, text=u'Research Package Output Folder:').pack(anchor=tk.W)
        destination_var = tk.StringVar(value=EXPORT_DIR)
        destination_entry = ttk.Entry(frame, textvariable=destination_var)
        destination_entry.pack(fill=tk.X, pady=4)

        def browse_destination():
            selected = tkFileDialog.askdirectory(parent=dialog, title=u'Select a folder for the Research Package', initialdir=destination_var.get() if os.path.isdir(destination_var.get()) else EXPORT_DIR)
            if selected:
                destination_var.set(selected)

        ttk.Button(frame, text=u'Browse...', command=browse_destination).pack(anchor=tk.E)
        buttons = ttk.Frame(frame)
        buttons.pack(fill=tk.X, pady=(8, 0))

        def cancel():
            dialog.grab_release()
            dialog.destroy()

        def accept():
            selections = profile_list.curselection()
            if not selections:
                tkMessageBox.showwarning(APP_TITLE, u'Select at least one research area.', parent=dialog)
                return
            destination = destination_var.get().strip()
            if not destination or not os.path.isdir(destination):
                tkMessageBox.showwarning(APP_TITLE, u'Select an existing folder.', parent=dialog)
                return
            selected_profile_ids = [ profile_ids[int(index)] for index in selections ]
            selected_theme_ids = sorted(set([ theme_id for profile_id in selected_profile_ids for theme_id in MOD_RESEARCH_PROFILES[profile_id]['themes'] ]))
            selected_titles = [ MOD_RESEARCH_PROFILES[key]['title'] for key in selected_profile_ids ]
            research_title = u' + '.join(selected_titles)
            research_key = '_'.join(selected_profile_ids)
            focus_items = [ MOD_RESEARCH_PROFILES[key]['focus'] for key in selected_profile_ids ]
            dialog.grab_release()
            dialog.destroy()
            self.start_package_export(destination, selected_theme_ids, research_title, research_key, selected_profile_ids, focus_items)

        ttk.Button(buttons, text=u'Create Research Package', command=accept).pack(side=tk.RIGHT, padx=(6, 0))
        ttk.Button(buttons, text=u'Cancel', command=cancel).pack(side=tk.RIGHT)
        profile_list.focus_set()
        return

    def start_package_export(self, destination, theme_ids, group_title, group_key, profile_ids = None, focus_items = None):
        self.export_active = True
        self.export_package_button.configure(state=tk.DISABLED)
        self.status_var.set(u'Preparing Research Package: %s...' % group_title)
        self.export_thread = threading.Thread(target=self.export_package_worker, args=(destination,
         theme_ids,
         group_title,
         group_key,
         profile_ids or [],
         focus_items or []))
        self.export_thread.daemon = True
        self.export_thread.start()

    def write_research_brief(self, package_path, theme_ids, profile_ids, focus_items):
        if not package_path or not os.path.isdir(package_path):
            return
        profile_titles = [ MOD_RESEARCH_PROFILES[key]['title'] for key in profile_ids if key in MOD_RESEARCH_PROFILES ]
        theme_titles = [ THEMATIC_THEMES[key]['title'] for key in theme_ids if key in THEMATIC_THEMES ]
        brief = {'research_profiles': profile_ids,
         'profile_titles': profile_titles,
         'theme_ids': theme_ids,
         'theme_titles': theme_titles,
         'research_focus': focus_items,
         'recommended_analysis': ['Identify classes, functions, methods and their signatures.',
                                  'Map call chains, events, lifecycle stages and dependencies.',
                                  'Record verified extension points and hook candidates.',
                                  'Include source paths and small contextual code excerpts.',
                                  'Separate verified findings from hypotheses and unknowns.',
                                  'Describe examples, risks, compatibility and cleanup requirements.'],
         'modding_goal': 'Practical knowledge for creating, extending, debugging and packaging World of Tanks Python mods.'}
        brief_path = os.path.join(package_path, 'MOD_RESEARCH_PLAN.json')
        with open(brief_path, 'wb') as stream:
            stream.write(_json_bytes(brief))
        readme_path = os.path.join(package_path, 'MOD_RESEARCH_README.txt')
        lines = ['WoT Mod Development Research Package',
         '=================================',
         '',
         'Selected research profiles:'] + [ '- ' + title for title in profile_titles ] + ['', 'Research focus:'] + [ '- ' + _text(item) for item in focus_items ] + ['', 'Included themes:'] + [ '- ' + _text(title) for title in theme_titles ] + ['',
         'Analysis checklist:',
         '- Identify API classes, methods, function signatures and arguments.',
         '- Map dependencies, event subscriptions, call chains and lifecycle.',
         '- Identify verified extension points/hooks and original-method handling.',
         '- Keep source path evidence and code context.',
         '- Label evidence as confirmed, inferred or unknown.',
         '- Note threading, cleanup, version compatibility and mod conflicts.',
         '- Prefer practical examples and reproducible tests.',
         '',
         'See MOD_RESEARCH_PLAN.json for machine-readable scope.']
        with open(readme_path, 'wb') as stream:
            stream.write('\n'.join(lines).encode('utf-8'))

    def export_package_worker(self, destination, theme_ids, group_title, group_key, profile_ids = None, focus_items = None):
        package_path = ''
        error_text = ''
        try:
            package_path = export_research_package(self.storage, destination, max_part_size=94371840, theme_ids=theme_ids, group_title=group_title, group_key=group_key)
            self.write_research_brief(package_path, theme_ids, profile_ids or [], focus_items or [])
        except Exception:
            error_text = traceback.format_exc()
            log_message(error_text)

        self.ui_queue.put(('research_export_finished', package_path, error_text))

    def process_queue(self):
        try:
            while True:
                item = self.ui_queue.get_nowait()
                kind = item[0]
                if kind == 'log':
                    self.status_var.set(to_unicode(item[1]))
                    log_message(item[1])
                elif kind == 'progress':
                    self.progress_var.set('%d / %d' % (item[1], item[2]))
                elif kind == 'scan_status':
                    stage = to_unicode(item[1])
                    detail = to_unicode(item[2])
                    completed = int(item[3] or 0)
                    total = int(item[4] or 0)
                    current_file = to_unicode(item[5])
                    elapsed = float(item[6] or 0.0)
                    workers = int(item[7] or 0)
                    slow_count = int(item[8] or 0)
                    self.scan_stage_var.set(stage)
                    self.scan_detail_var.set(detail)
                    if current_file:
                        self.scan_file_var.set(u'Last file: %s' % current_file)
                    if total > 0:
                        percent = min(100.0, completed * 100.0 / total)
                        self.scan_progressbar.configure(maximum=100)
                        self.scan_progressbar['value'] = percent
                        self.scan_metrics_var.set(u'Progress: %d / %d (%.1f%%) | Elapsed: %.1f s | Worker processes: %d | Slow files: %d' % (completed,
                         total,
                         percent,
                         elapsed,
                         workers,
                         slow_count))
                    else:
                        self.scan_metrics_var.set(u'Stage time: %.1f s' % elapsed)
                elif kind == 'repl_connection':
                    self.update_repl_connection_status(item[1], item[2])
                elif kind == 'research_export_finished':
                    self.export_active = False
                    self.export_package_button.configure(state=tk.NORMAL)
                    if item[2]:
                        self.status_var.set(u'Research Package export failed.')
                        tkMessageBox.showerror(APP_TITLE, to_unicode(item[2]))
                    else:
                        self.status_var.set(u'Research Package created successfully.')
                        tkMessageBox.showinfo(APP_TITLE, u'Research Package created:\n%s\n\nThe SQLite database was not modified and was not included in the export.' % item[1])
                elif kind == 'knowledge_index_ready':
                    self.db_loading = False
                    self.load_db_button.configure(state=tk.NORMAL)
                    if item[2]:
                        self.knowledge_index_ready = os.path.isfile(self.knowledge_index.db_path)
                        self.status_var.set(u'Knowledge index build failed.')
                        tkMessageBox.showerror(APP_TITLE, to_unicode(item[2]))
                    else:
                        self.knowledge_index_ready = True
                        self.status_var.set(u'Knowledge index ready: %d source records indexed.' % item[1])
                        self.load_tree()
                elif kind == 'db_loaded':
                    self.db_loading = False
                    self.storage = item[1]
                    self.load_db_button.configure(state=tk.NORMAL)
                    self.status_var.set(u'Database loaded. Preparing the thematic tree...')
                    self.load_tree()
                elif kind == 'db_load_error':
                    self.db_loading = False
                    self.load_db_button.configure(state=tk.NORMAL)
                    self.status_var.set(u'Database loading error.')
                    tkMessageBox.showerror(APP_TITLE, u'Could not load the database:\n%s' % to_unicode(item[1]))
                elif kind == 'scan_finished':
                    self.set_scan_controls(False)
                    self.status_var.set(u'Scanning completed.')
                    self.progress_var.set('')
                    self.scan_stage_var.set(u'Scanning completed')
                    self.scan_detail_var.set(u'Scan finished. Rebuilding the JSONL search index...')
                    self.load_tree()
                    self.load_db()

        except Queue.Empty:
            pass

        if not self.closing:
            self.root.after(100, self.process_queue)

    def on_close(self):
        if self.scan_active:
            if not tkMessageBox.askyesno(APP_TITLE, u'Scanning is still running.\nStop it and close the application?'):
                return
            self.stop_event.set()
            self.closing = True
            self.root.after(200, self.check_shutdown)
            return
        if self.export_active:
            if not tkMessageBox.askyesno(APP_TITLE, u'Research Package export is still running.\nWait for it to finish before closing?'):
                return
            self.closing = True
            self.root.after(200, self.check_shutdown)
            return
        if self.repl_connecting:
            if not tkMessageBox.askyesno(APP_TITLE, u'Connection check is still running.\nClose the application?'):
                return
        self.finish_close()

    def check_shutdown(self):
        scan_running = self.scan_thread and self.scan_thread.is_alive()
        export_running = self.export_thread and self.export_thread.is_alive()
        if scan_running or export_running:
            self.root.after(200, self.check_shutdown)
            return
        self.finish_close()

    def finish_close(self):
        try:
            self.settings.client_folder = self.client_var.get().strip()
            self.settings.project_folder = self.project_var.get().strip()
            self.settings.host = self.host_var.get()
            self.settings.port = int(self.port_var.get())
            self.settings.save()
        except Exception:
            pass

        try:
            if self.storage:
                self.storage.close()
        except Exception:
            pass

        self.root.destroy()


def main():
    ensure_directories()
    root = tk.Tk()
    app = WoTApiBrowser(root)
    root.mainloop()


if __name__ == '__main__':
    multiprocessing.freeze_support()
    main()