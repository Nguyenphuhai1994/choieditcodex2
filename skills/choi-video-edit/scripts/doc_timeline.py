"""Đọc tóm tắt timeline Choi và Recap. Chỉ đọc JSON cục bộ, không mở media."""
import argparse
import json
from fractions import Fraction
from pathlib import Path


def number(v):
    return Fraction(str(v))


def seconds_interval(item):
    start = number(item["start"])
    end = number(item["end"]) if "end" in item else start + number(item["duration"])
    if end <= start:
        raise ValueError("Khoảng thời gian lớp không hợp lệ")
    return start, end


def inspect(path, span=None, limit=20, audio=False):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict) or limit < 1:
        raise ValueError("Cần một đối tượng JSON và giới hạn dương.")
    canvas = data.get("canvas")
    recap = (all(k in data for k in ("clips", "frames", "fps", "draftID"))
             and ("audioEdits" in data or "frameOffset" in data.get("keyFields", [])))
    if recap:
        fps = number(data["fps"])
        size = [data["width"], data["height"]]
        frames = data["frames"]
        layers = ["clips"]
        mode = "recap"
    elif isinstance(canvas, dict) and canvas.get("frameEndExclusive") is True and "video" in data:
        fps = number(canvas["fps"])
        size = [canvas["width"], canvas["height"]]
        frames = round(number(canvas["duration"]) * fps)
        layers = ["video", "text", "photos"]
        mode = "choi"
    elif (isinstance(canvas, list) and data.get("time_unit") == "second"
          and data.get("schema") == 1 and isinstance(data.get("video"), dict)
          and isinstance(data.get("audio"), list)):
        size, frames, fps = canvas, data["frames"], number(data["fps"])
        layers = ["video", "texts"]
        mode = "mix"
    else:
        raise ValueError("Chưa hỗ trợ cấu trúc hoặc đơn vị thời gian của tệp này.")
    if fps <= 0 or type(frames) is not int or frames <= 0:
        raise ValueError("FPS hoặc số frame không hợp lệ.")
    visual = {k: data.get(k, []) for k in layers}
    if mode == "mix":
        visual["video"] = [data["video"]]
    if any(not isinstance(v, list) for v in visual.values()):
        raise ValueError("Cấu trúc lớp hình chưa được hỗ trợ.")
    result = {"file": str(path.resolve()), "version": data.get("id") or path.parent.name,
              "size": size, "fps": str(fps), "seconds": round(float(frames / fps), 6),
              "review": data.get("review", "chưa xác định"),
              "master": data.get("output") or (data.get("master") or {}).get("file"),
              "counts": {key: len(v) for key, v in visual.items()}}
    if recap:
        style = data.get("style") or {}
        result["style"] = {k: style[k] for k in ("provider", "report", "refSha") if k in style}
        result["audio_groups"] = list(data.get("audioEdits") or data.get("sound") or {})
        assets = data.get("assets", {})
        visual = {"clips": []}
        groups = {"audio": []}
        for clip in data["clips"]:
            kind = assets.get(clip.get("asset"), {}).get("kind")
            if kind == "audio":
                groups["audio"].append(clip)
            elif kind in ("video", "image", "photo"):
                visual["clips"].append(clip)
            else:
                raise ValueError("Thiếu loại tài nguyên Recap. Kiểm tra assets và track gốc.")
        result["counts"] = {"visual_clips": len(visual["clips"]), "audio_clips": len(groups["audio"])}
        if audio and not groups["audio"]:
            raise ValueError("Không thấy clip tiếng riêng. Kiểm tra audioEdits, sound và tiếng gốc.")
    else:
        groups = ({"audio": data["audio"]} if mode == "mix" else
                  {k: v for k, v in data.get("audio", {}).items() if isinstance(v, list)})
        result["audio_groups"] = {k: len(v) for k, v in groups.items()}
        result["scripts"] = [k for k in data.get("recipe", {}) if k.endswith(".py")]
        if audio and not groups:
            raise ValueError("Không có nhóm âm thanh đủ dữ liệu để lọc.")
    if audio and not span:
        raise ValueError("Dùng --audio cùng --giay TU DEN.")
    if not span:
        return result
    lo, hi = map(number, span)
    if not 0 <= lo < hi or lo * fps >= frames:
        raise ValueError("Khoảng giây không hợp lệ hoặc nằm ngoài video.")
    hi = min(hi, frames / fps)
    rows = []
    for key, items in (groups if audio else visual).items():
        for item in items:
            if mode == "mix" or (audio and mode == "choi"):
                start, end = seconds_interval(item)
            else:
                a, b = (item["start"], item["end"]) if recap else (item["inFrame"], item["outFrame"])
                if type(a) is not int or type(b) is not int or not 0 <= a < b <= frames:
                    raise ValueError("Mốc frame không đúng định dạng. Kiểm tra timeline gốc.")
                start, end = a / fps, b / fps
            if start < hi and end > lo:
                fields = ("id", "asset", "layer", "track", "text", "role", "muted", "precomposed")
                v = {k: item[k] for k in fields if k in item}
                rows.append((start, dict(group=key, start_s=round(float(start), 6),
                                         end_s=round(float(end), 6), **v)))
    rows.sort(key=lambda r: r[0])
    prefix = "audio" if audio else "visual"
    result[prefix + "_matches"] = len(rows)
    result[prefix + "_rows"] = [r for _, r in rows[:limit]]
    result["omitted"] = max(0, len(rows) - limit)
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file", type=Path, help="manifest.json Choi, mix-v3 hoặc timeline.json Recap")
    ap.add_argument("--giay", nargs=2, metavar=("TU", "DEN"), help="Giao với đoạn [từ, đến), đơn vị giây")
    ap.add_argument("--audio", action="store_true", help="Lọc clip âm thanh riêng thay cho lớp hình")
    ap.add_argument("--limit", type=int, default=20, help="Số lớp tối đa, mặc định 20")
    args = ap.parse_args()
    try:
        print(json.dumps(inspect(args.file, args.giay, args.limit, args.audio),
                         ensure_ascii=False, separators=(",", ":")))
    except (OSError, ValueError, TypeError, KeyError, ArithmeticError, AttributeError) as exc:
        ap.error(str(exc))
