import json


def csv_to_records(text: str) -> list[dict]:
    lines = text.strip().splitlines()
    if not lines:
        return []

    header = [cell.strip() for cell in lines[0].split(",")]
    records = []
    for line in lines[1:]:
        if not line.strip():
            continue
        values = [cell.strip() for cell in line.split(",")]
        record = {}
        for i, name in enumerate(header):
            record[name] = values[i] if i < len(values) else ""
        records.append(record)
    return records


def _parse_scalar(value: str):
    value = value.strip()
    if value in ("true", "yes"):
        return True
    if value in ("false", "no"):
        return False
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        pass
    return value


def parse_settings(lines: list[str]) -> dict:
    result = {}
    current_list_key = None

    for raw in lines:
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue

        stripped = line.lstrip()

        if stripped.startswith("- "):
            item = stripped[2:].strip()
            if current_list_key is not None:
                result[current_list_key].append(_parse_scalar(item))
            continue

        if ":" in stripped:
            key, _, value = stripped.partition(":")
            key = key.strip()
            value = value.strip()
            if value == "":
                result[key] = []
                current_list_key = key
            else:
                result[key] = _parse_scalar(value)
                current_list_key = None

    return result


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    merged = []
    for row in rows:
        row_key = str(row.get(key, ""))
        addition = extra.get(row_key, {})
        combined = {**addition, **row}
        merged.append(combined)
    return merged


def records_to_json(records: list[dict]) -> str:
    """Список словарей → JSON: отступ 2, ключи по алфавиту, кириллица как есть."""
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)