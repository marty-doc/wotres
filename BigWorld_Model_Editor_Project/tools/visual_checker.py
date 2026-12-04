# -*- coding: utf-8 -*-
"""
Автономный валидатор 3D-моделей World of Tanks / BigWorld (Python 2.7).
Основан на логике src/tools/resourcechecker/visual_checker.cpp.
Не требует внешних библиотек — работает со стандартной библиотекой Python 2.7.

Использование из командной строки:
    python visual_checker.py <путь_к_model_или_visual> [--max-tris 60000] [--max-depth 32] [--req-hp HP_turretJoint,HP_gunJoint] [--strict-hp] [--res-root D:/WoT/res]
"""

import os
import sys
import math
import struct
import xml.etree.ElementTree as ET


# Константы форматов BigWorld
PACKED_XML_MAGIC = 0x62a14e45
BIN_SECTION_MAGIC = 0x42a14e65

TYPE_DATA_SECTION = 0x0
TYPE_STRING       = 0x1
TYPE_INT          = 0x2
TYPE_FLOAT        = 0x3
TYPE_BOOL         = 0x4
TYPE_BLOB         = 0x5
TYPE_ENCRYPTED    = 0x6

# Известные форматы вершин WoT / BigWorld и размер одной вершины в байтах
KNOWN_VERTEX_FORMATS = {
    'xyznuv': 32,
    'xyznduv': 36,
    'xyznuvtb': 32,
    'xyznuvi': 36,
    'xyznuvitb': 44,
    'xyznuviiiww': 37,
    'xyznuviiiwwtb': 37,
    'xyznuv2tb': 40,
    'SET3/xyznuvtbpc': 40,
    'SET3/xyznuv2tbpc': 48,
    'SET3/xyznuviiiwwtbpc': 45,
}


class VisualCheckerError(Exception):
    pass


# =============================================================================
# 1. Встроенный декодер PackedSection (бинарный XML BigWorld)
# =============================================================================

def _is_packed_xml(data):
    if len(data) < 5:
        return False
    return struct.unpack('<I', data[:4])[0] == PACKED_XML_MAGIC


def _unpack_xml_value(vtype, raw_bytes):
    if vtype == TYPE_STRING:
        return raw_bytes.decode('utf-8', errors='replace')
    elif vtype == TYPE_INT:
        l = len(raw_bytes)
        if l == 0:
            return "0"
        elif l == 1:
            return str(struct.unpack('<b', raw_bytes)[0])
        elif l == 2:
            return str(struct.unpack('<h', raw_bytes)[0])
        elif l == 4:
            return str(struct.unpack('<i', raw_bytes)[0])
        elif l == 8:
            return str(struct.unpack('<q', raw_bytes)[0])
        return "0"
    elif vtype == TYPE_FLOAT:
        cnt = len(raw_bytes) // 4
        if cnt == 0:
            return "0.0"
        floats = struct.unpack('<' + 'f' * cnt, raw_bytes)
        return " ".join("{:.6g}".format(f) for f in floats)
    elif vtype == TYPE_BOOL:
        return "true" if (len(raw_bytes) > 0 and raw_bytes[0] != "\x00") else "false"
    elif vtype == TYPE_ENCRYPTED:
        raise VisualCheckerError("Обнаружена зашифрованная секция PackedSection (TYPE_ENCRYPTED).")
    return ""


def load_xml_tree(file_path):
    """Читает текстовый или бинарный PackedSection XML и возвращает корневой ElementTree.Element."""
    with open(file_path, 'rb') as f:
        data = f.read()

    if not _is_packed_xml(data):
        try:
            return ET.fromstring(data)
        except ET.ParseError as e:
            raise VisualCheckerError("Ошибка синтаксиса XML в '{}': {}".format(file_path, str(e)))

    version = ord(data[4])
    if version != 0:
        raise VisualCheckerError("Неподдерживаемая версия PackedSection: {}".format(version))

    pos = 5
    strings = []
    while pos < len(data):
        end_str = data.find('\x00', pos)
        if end_str == -1:
            raise VisualCheckerError("Повреждена таблица строк PackedSection.")
        if end_str == pos:
            pos += 1
            break
        strings.append(data[pos:end_str].decode('utf-8', errors='replace'))
        pos = end_str + 1

    def parse_node(offset, tag_name):
        if offset + 6 > len(data):
            raise VisualCheckerError("Неожиданный конец файла PackedSection.")
        children_count = struct.unpack('<H', data[offset:offset + 2])[0]
        self_desc = struct.unpack('<I', data[offset + 2:offset + 6])[0]
        self_end = self_desc & 0x0FFFFFFF
        self_type = (self_desc >> 28) & 0xF

        records_start = offset + 6
        records_end = records_start + children_count * 6
        elem = ET.Element(tag_name)

        if self_end > 0:
            elem.text = _unpack_xml_value(self_type, data[records_end:records_end + self_end])

        curr_data_pos = records_end + self_end
        for i in range(children_count):
            rec_off = records_start + i * 6
            child_desc, name_idx = struct.unpack('<IH', data[rec_off:rec_off + 6])
            child_end = child_desc & 0x0FFFFFFF
            child_type = (child_desc >> 28) & 0xF
            child_name = strings[name_idx] if name_idx < len(strings) else "unknown"

            child_len = child_end - (curr_data_pos - records_end)
            child_slice = data[curr_data_pos:curr_data_pos + child_len]
            curr_data_pos += child_len

            if child_type == TYPE_DATA_SECTION:
                elem.append(parse_node(curr_data_pos - child_len, child_name))
            else:
                c_el = ET.Element(child_name)
                c_el.text = _unpack_xml_value(child_type, child_slice)
                elem.append(c_el)

        return elem

    return parse_node(pos, "root")


# =============================================================================
# 2. Встроенный парсер бинарного контейнера .primitives (BinSection)
# =============================================================================

def _align4(size):
    rem = size % 4
    return size if rem == 0 else size + (4 - rem)


def read_bin_sections(prim_path):
    """Извлекает секции из бинарного контейнера .primitives."""
    with open(prim_path, 'rb') as f:
        data = f.read()

    if len(data) < 8:
        raise VisualCheckerError("Файл .primitives слишком мал или пуст.")

    magic = struct.unpack('<I', data[:4])[0]
    if magic != BIN_SECTION_MAGIC:
        raise VisualCheckerError("Неверная сигнатура BinSection: 0x{:08x}".format(magic))

    index_len = struct.unpack('<I', data[-4:])[0]
    index_start = len(data) - 4 - index_len
    if index_start < 4:
        raise VisualCheckerError("Повреждена таблица оглавления BinSection.")

    sections = {}
    idx_pos = index_start
    data_pos = 4
    while idx_pos < len(data) - 4:
        blob_len, _, name_len = struct.unpack('<I16sI', data[idx_pos:idx_pos + 24])
        idx_pos += 24
        name = data[idx_pos:idx_pos + name_len].decode('utf-8', errors='replace')
        idx_pos += _align4(name_len)
        sections[name] = data[data_pos:data_pos + blob_len]
        data_pos += _align4(blob_len)

    return sections


# =============================================================================
# 3. Логика проверок (перенесено из visual_checker.cpp)
# =============================================================================

def _parse_vec3(text, default=(0.0, 0.0, 0.0)):
    if not text:
        return default
    parts = text.strip().split()
    if len(parts) < 3:
        return default
    try:
        return (float(parts[0]), float(parts[1]), float(parts[2]))
    except ValueError:
        return default


def _check_nodes_recursive(node_el, seen_names, duplicates, hardpoints):
    """Рекурсивно проверяет дубликаты имён костей, HardPoints и глубину иерархии."""
    if node_el is None:
        return 0

    ident = (node_el.findtext("identifier") or "").strip()
    if ident:
        if ident in seen_names:
            duplicates.add(ident)
        else:
            seen_names.add(ident)

        if ident.startswith("HP_"):
            hardpoints.add(ident)

    max_child_depth = 0
    for child_node in node_el.findall("node"):
        d = _check_nodes_recursive(child_node, seen_names, duplicates, hardpoints)
        if d > max_child_depth:
            max_child_depth = d

    return max_child_depth + 1


def _is_valid_flash_hp(hp_name):
    """Правило из visual_checker.cpp: HP_flash или HP_flash01..HP_flash99."""
    if hp_name == "HP_flash":
        return True
    if len(hp_name) == 10 and hp_name.startswith("HP_flash"):
        return hp_name[8].isdigit() and hp_name[9].isdigit()
    return False


def check_visual_and_primitives(visual_path, prim_path=None, model_path=None, rules=None):
    """
    Выполняет полную проверку 3D-ассета по правилам BigWorld / WoT ResourceChecker.
    Возвращает кортеж: (is_valid: bool, errors: list[str], report: dict)
    """
    rules = rules or {}
    min_size = rules.get('min_size', (0.0, 0.0, 0.0))
    max_size = rules.get('max_size', (0.0, 0.0, 0.0))
    min_triangles = rules.get('min_triangles', 1)
    max_triangles = rules.get('max_triangles', 0)
    max_hierarchy_depth = rules.get('max_hierarchy_depth', 0)
    required_hardpoints = set(rules.get('required_hardpoints', []))
    check_unknown_hp = rules.get('check_unknown_hardpoints', False)
    res_root = rules.get('res_root', None)

    errors = []
    report = {
        'triangles': 0,
        'vertices': 0,
        'nodes': 0,
        'hardpoints': [],
        'materials': 0,
        'has_bsp2': False
    }

    # Пропуск проверок для коллизионных визуалов (_bsp.)
    if "_bsp." in os.path.basename(visual_path).lower():
        return True, [], report

    if not os.path.isfile(visual_path):
        return False, ["Файл visual не найден: {}".format(visual_path)], report

    # Определяем путь к .primitives автоматически, если не передан
    if prim_path is None:
        base_no_ext = os.path.splitext(visual_path)[0]
        if os.path.isfile(base_no_ext + ".primitives_processed"):
            prim_path = base_no_ext + ".primitives_processed"
        else:
            prim_path = base_no_ext + ".primitives"

    # 1. Проверка .model (если передан или найден рядом)
    if model_path is None:
        cand_model = os.path.splitext(visual_path)[0] + ".model"
        if os.path.isfile(cand_model):
            model_path = cand_model

    if model_path and os.path.isfile(model_path):
        try:
            mod_root = load_xml_tree(model_path)
            vis_ref = (mod_root.findtext("nodelessVisual") or mod_root.findtext("nodefullVisual") or "").strip()
            if not vis_ref:
                errors.append("В файле .model отсутствует ссылка <nodelessVisual> или <nodefullVisual>.")
        except VisualCheckerError as e:
            errors.append(str(e))

    # 2. Загрузка .visual
    try:
        vis_root = load_xml_tree(visual_path)
    except VisualCheckerError as e:
        return False, [str(e)], report

    # 3. Проверка BoundingBox (габариты и валидность координат)
    bb_min = _parse_vec3(vis_root.findtext("boundingBox/min"), None)
    bb_max = _parse_vec3(vis_root.findtext("boundingBox/max"), None)

    if bb_min is None or bb_max is None:
        errors.append("В .visual отсутствует или повреждён <boundingBox>.")
    else:
        for axis_idx, axis_name in enumerate(('X', 'Y', 'Z')):
            if math.isnan(bb_min[axis_idx]) or math.isnan(bb_max[axis_idx]) or math.isinf(bb_min[axis_idx]) or math.isinf(bb_max[axis_idx]):
                errors.append("BoundingBox содержит NaN/Inf по оси {}.".format(axis_name))
            if bb_min[axis_idx] > bb_max[axis_idx]:
                errors.append("Некорректный BoundingBox по оси {}: min ({}) > max ({}).".format(
                    axis_name, bb_min[axis_idx], bb_max[axis_idx]
                ))

        size = (bb_max[0] - bb_min[0], bb_max[1] - bb_min[1], bb_max[2] - bb_min[2])
        if (min_size[0] > 0.0 and size[0] < min_size[0]) or            (min_size[1] > 0.0 and size[1] < min_size[1]) or            (min_size[2] > 0.0 and size[2] < min_size[2]):
            errors.append("Модель слишком мала ({:.3f}, {:.3f}, {:.3f}), минимум: {}".format(
                size[0], size[1], size[2], min_size
            ))

        if (max_size[0] > 0.0 and size[0] > max_size[0]) or            (max_size[1] > 0.0 and size[1] > max_size[1]) or            (max_size[2] > 0.0 and size[2] > max_size[2]):
            errors.append("Модель слишком велика ({:.3f}, {:.3f}, {:.3f}), максимум: {}".format(
                size[0], size[1], size[2], max_size
            ))

    # 4. Проверка иерархии костей (<node>) и HardPoints
    root_node = vis_root.find("node")
    if root_node is None:
        errors.append("В .visual отсутствует корневой узел <node> (Scene Root).")
    else:
        seen_nodes = set()
        dup_nodes = set()
        found_hps = set()
        depth = _check_nodes_recursive(root_node, seen_nodes, dup_nodes, found_hps)

        report['nodes'] = len(seen_nodes)
        report['hardpoints'] = sorted(list(found_hps))

        for dup in sorted(dup_nodes):
            errors.append("Дублирующееся имя кости/узла в иерархии: '{}'".format(dup))

        if max_hierarchy_depth > 0 and depth > max_hierarchy_depth:
            errors.append("Слишком глубокая иерархия костей ({}), максимум: {}".format(depth, max_hierarchy_depth))

        for req_hp in sorted(required_hardpoints):
            if req_hp not in found_hps:
                errors.append("Отсутствует обязательный HardPoint: '{}'".format(req_hp))

        if check_unknown_hp:
            for hp in sorted(found_hps):
                if hp not in required_hardpoints and not _is_valid_flash_hp(hp):
                    errors.append("Неизвестный HardPoint: '{}'".format(hp))

    # 5. Проверка материалов, шейдеров и текстур (запрет пробелов из visual_checker.cpp)
    render_sets = vis_root.findall("renderSet")
    if not render_sets:
        errors.append("В .visual не найдено ни одной секции <renderSet>.")

    referenced_vert_secs = set()
    referenced_ind_secs = set()

    for rs in render_sets:
        for geom in rs.findall("geometry"):
            v_sec = (geom.findtext("vertices") or "").strip()
            i_sec = (geom.findtext("primitive") or "").strip()
            if v_sec:
                referenced_vert_secs.add(v_sec)
            if i_sec:
                referenced_ind_secs.add(i_sec)

            pgs = geom.findall("primitiveGroup")
            if not pgs:
                errors.append("Секция <geometry> не содержит ни одной <primitiveGroup>.")

            for pg in pgs:
                report['materials'] += 1
                mat = pg.find("material")
                if mat is None:
                    errors.append("В <primitiveGroup> отсутствует секция <material>.")
                    continue

                fx_path = (mat.findtext("fx") or "").strip()
                if not fx_path:
                    errors.append("В материале '{}' не указан шейдер <fx>.".format(
                        (mat.findtext("identifier") or "unknown").strip()
                    ))
                elif " " in fx_path:
                    errors.append("Недопустимый пробел в пути шейдера: '{}'".format(fx_path))

                # Проверка всех текстурных свойств
                tex_legacy = (mat.findtext("textureormfm") or "").strip()
                if tex_legacy and " " in tex_legacy:
                    errors.append("Недопустимый пробел в имени текстуры: '{}'".format(tex_legacy))

                for prop in mat.findall("property"):
                    tex_val = (prop.findtext("Texture") or "").strip()
                    if tex_val:
                        if " " in tex_val:
                            errors.append("Недопустимый пробел в пути текстуры '{}': '{}'".format(
                                (prop.text or "").strip(), tex_val
                            ))
                        if res_root:
                            full_tex = os.path.join(res_root, tex_val.replace('/', os.sep))
                            if not os.path.isfile(full_tex):
                                errors.append("Текстура не найдена на диске: '{}'".format(tex_val))

    # 6. Проверка бинарного файла .primitives
    if not os.path.isfile(prim_path):
        errors.append("Файл геометрии не найден: {}".format(prim_path))
    else:
        try:
            sections = read_bin_sections(prim_path)
            report['has_bsp2'] = ('bsp2' in sections)

            # Проверяем наличие всех секций, на которые ссылается .visual
            for vs in referenced_vert_secs:
                if vs not in sections:
                    errors.append("В .primitives отсутствует секция вершин '{}', указанная в .visual.".format(vs))
            for isec in referenced_ind_secs:
                if isec not in sections:
                    errors.append("В .primitives отсутствует секция индексов '{}', указанная в .visual.".format(isec))

            total_tris = 0
            total_verts = 0

            for sec_name, blob in sections.items():
                # Проверка секций вершин
                if sec_name.endswith("vertices") and not sec_name.endswith("mvertices"):
                    if len(blob) < 68:
                        errors.append("Повреждён заголовок секции вершин '{}'.".format(sec_name))
                        continue
                    fmt_raw, v_count = struct.unpack('<64sI', blob[:68])
                    fmt_name = fmt_raw.split('\x00')[0]
                    total_verts += v_count

                    if fmt_name not in KNOWN_VERTEX_FORMATS:
                        errors.append("Неизвестный формат вершин '{}' в секции '{}'.".format(fmt_name, sec_name))
                    else:
                        expected_bytes = 68 + v_count * KNOWN_VERTEX_FORMATS[fmt_name]
                        if len(blob) < expected_bytes:
                            errors.append("Секция вершин '{}' обрезана: ожидалось {} байт, получено {}.".format(
                                sec_name, expected_bytes, len(blob)
                            ))

                # Проверка секций индексов
                elif sec_name.endswith("indices"):
                    if len(blob) < 72:
                        errors.append("Повреждён заголовок секции индексов '{}'.".format(sec_name))
                        continue
                    ifmt_raw, i_count, grp_count = struct.unpack('<64sII', blob[:72])
                    ifmt = ifmt_raw.split('\x00')[0]
                    if ifmt not in ('list', 'list32'):
                        errors.append("Неизвестный формат индексов '{}' в секции '{}'.".format(ifmt, sec_name))
                        continue

                    if i_count % 3 != 0:
                        errors.append("Число индексов ({}) в '{}' не кратно 3 (неполные треугольники).".format(i_count, sec_name))

                    total_tris += i_count // 3
                    idx_size = 4 if ifmt == 'list32' else 2
                    expected_i_bytes = 72 + i_count * idx_size + grp_count * 16
                    if len(blob) < expected_i_bytes:
                        errors.append("Секция индексов '{}' обрезана: ожидалось {} байт, получено {}.".format(
                            sec_name, expected_i_bytes, len(blob)
                        ))

            report['triangles'] = total_tris
            report['vertices'] = total_verts

            if max_triangles > 0 and total_tris > max_triangles:
                errors.append("Слишком много треугольников ({}), допустимый максимум: {}.".format(total_tris, max_triangles))
            if total_tris < min_triangles:
                errors.append("Слишком мало треугольников ({}), минимум: {}.".format(total_tris, min_triangles))

        except VisualCheckerError as e:
            errors.append(str(e))

    # 7. Базовая проверка порталов (если есть <boundary>/<portal>)
    for boundary in vis_root.findall("boundary"):
        for portal in boundary.findall("portal"):
            pts = portal.findall("point")
            if len(pts) < 3:
                errors.append("Портал содержит менее 3 точек ({}).".format(len(pts)))

    return (len(errors) == 0), errors, report


# =============================================================================
# 4. Точка входа CLI (для запуска из командной строки Python 2.7)
# =============================================================================

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Автономный валидатор 3D-моделей WoT / BigWorld (Python 2.7)")
        print("Использование:")
        print("  python visual_checker.py <файл.visual|.visual_processed|.model> [опции]")
        print("\nОпции:")
        print("  --max-tris <N>       Максимальное число треугольников (по умолчанию без лимита)")
        print("  --max-depth <N>      Максимальная глубина дерева костей")
        print("  --req-hp <list>      Обязательные HardPoints через запятую (напр. HP_turretJoint,HP_gunJoint)")
        print("  --strict-hp          Запретить любые неизвестные HP_ узлы")
        print("  --res-root <dir>     Корневая папка res/ для проверки наличия .dds текстур на диске")
        sys.exit(1)

    target_file = sys.argv[1]
    if target_file.lower().endswith(".model"):
        base = os.path.splitext(target_file)[0]
        if os.path.isfile(base + ".visual_processed"):
            vis_file = base + ".visual_processed"
        else:
            vis_file = base + ".visual"
        mod_file = target_file
    else:
        vis_file = target_file
        mod_file = None

    cli_rules = {}
    args = sys.argv[2:]
    idx = 0
    while idx < len(args):
        if args[idx] == '--max-tris' and idx + 1 < len(args):
            cli_rules['max_triangles'] = int(args[idx + 1])
            idx += 2
        elif args[idx] == '--max-depth' and idx + 1 < len(args):
            cli_rules['max_hierarchy_depth'] = int(args[idx + 1])
            idx += 2
        elif args[idx] == '--req-hp' and idx + 1 < len(args):
            cli_rules['required_hardpoints'] = [x.strip() for x in args[idx + 1].split(',') if x.strip()]
            idx += 2
        elif args[idx] == '--strict-hp':
            cli_rules['check_unknown_hardpoints'] = True
            idx += 1
        elif args[idx] == '--res-root' and idx + 1 < len(args):
            cli_rules['res_root'] = args[idx + 1]
            idx += 2
        else:
            idx += 1

    is_ok, err_list, info = check_visual_and_primitives(vis_file, model_path=mod_file, rules=cli_rules)

    print("=== Отчёт проверки: {} ===".format(os.path.basename(vis_file)))
    print("Вершин: {vertices} | Треугольников: {triangles} | Костей: {nodes} | Материалов: {materials} | BSP2: {has_bsp2}".format(**info))
    if info['hardpoints']:
        print("Найденные HardPoints: {}".format(", ".join(info['hardpoints'])))

    if is_ok:
        print("\n[OK] Модель прошла все проверки без ошибок!")
        sys.exit(0)
    else:
        print("\n[ОШИБКИ] Обнаружено проблем: {}".format(len(err_list)))
        for num, err in enumerate(err_list, 1):
            print("  {}. {}".format(num, err))
        sys.exit(2)
