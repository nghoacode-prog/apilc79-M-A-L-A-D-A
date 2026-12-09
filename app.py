"""
════════════════════════════════════════════════════════════════════════════════
• v36: GIỮ engine DCP v2 — chỉ sửa lỗi văng predict() ("50%" chưa escape) gây CHỜ + chặn lỗi engine không cho bàn rơi vào CHỜ
• v37: GIỮ engine DCP v2 gốc; kèo dự phòng (khi chưa có bằng chứng) = phân tích thật DCP v3 (cầu lag fixed-share + Markov + hazard nhịp)
  thay cho "tần suất nền" (hết kẹt full TÀI/XỈU) · mọi kèo đều tính WIN/LOSE, KHÔNG skip/chờ · sửa lỗi văng predict() ("50%" chưa escape)
• v34: THAY ENGINE BẰNG DCP v2 (Dynamic Context Predictor) — chu kỳ nhịp 4 khung S15/S30/M60/L120 + BASE,
  4 tín hiệu báo gãy cầu (age/decay/boundary/dice), trọng số học online, tin cậy theo Wilson; cần ≥ 25 phiên,
  không đủ lợi thế thì NGHỈ PHIÊN · LỊCH SỬ DỰ ĐOÁN làm lại: bảng 50 ô + 50 dòng hiện đủ, không khung kéo
• API dự đoán (Hũ + MD5) chỉ dùng được SAU khi kích hoạt key tại /makey
• Hệ thống GÓI (ngày/tuần/tháng...), ĐƠN HÀNG, tạo key SLL có đơn hàng đẹp
• Mỗi key gắn thiết bị (device) khi kích hoạt — admin xem info đầy đủ
• Render free: /tmp + backup cloud Gist (GIST_TOKEN + GIST_ID) → không mất key
• v32: CẦU 2 TẦNG — nhận diện 4→8 phiên + phân tích phụ 8→12 phiên (theo/bẻ/đổi cầu) · 106 mẫu cầu · giữ cầu ổn định · API: cau_v32, huong
• Engine 84 model + tầng phân tích cầu NGẮN / TRUNG / DÀI + bộ ổn định dài hạn
• v7: ĐA KHUNG CẦU 3 TẦNG 4/13/24 (conviction gate — thiếu mẫu/cầu chưa lệch
  rõ thì MULTIW bỏ phiếu) · CHỈNH GIÁ GÓI TRỰC TIẾP /admin/api/packages/<id>/price + bảng sửa
  giá trong tab Bán key · 26 mẫu tin nhắn thanh toán đẹp cho Telegram
• v7.1: HỆ CTV — admin tạo tk CTV + cấp quyền chi tiết (tạo key, khóa/mở key,
  cộng hạn, tự nhập giá, xem lượt gọi) + hạn mức key/ngày + gói được phép bán;
  CTV tạo key BẮT BUỘC tên khách; portal riêng /ctv; admin xem chi tiết CTV:
  keys, đơn hàng, doanh thu, key theo ngày, nhật ký toàn bộ hành động
• v9: THANH TOÁN CTV — đơn thanh toán điện tử + QR BIDV VietQR (điền sẵn tiền + nội dung),
  CTV chuyển khoản → bấm "Đã thanh toán" + gửi bill → ADMIN DUYỆT TAY; quá giờ chốt (SETTLE_TO)
  còn nợ & chưa báo thanh toán → TỰ ĐỘNG THU HỒI toàn bộ key + khóa chức năng; duyệt xong tự mở lại
• v10: ADMIN NÂNG CẤP — Tổng quan thông minh (cảnh báo, doanh thu, top CTV, gia hạn, ngủ đông) · tab KHÁCH HÀNG
  (hồ sơ + thiết bị + lịch sử) · tab LỊCH SỬ KEY (tạo/kích hoạt/gọi API/hết hạn/hành động CTV) · chi tiết CTV 6 tab ·
  link + tin nhắn đăng nhập CTV (/ctv, /ctv/login) · PHÂN TÍCH CHU KỲ có kiểm định thống kê + backtest tự đo
• v11: SIẾT CHU KỲ — chỉ công nhận 1 chu kỳ chủ đạo duy nhất (z ≥ 3.0 sau hiệu chỉnh đa phép thử
  + CẢ NỬA TRƯỚC lẫn nửa sau phải cùng hướng = "tính liên tục"), tín hiệu mâu thuẫn → CHỜ không chơi ·
  MULTIW siết cổng: cần ≥ 2 khung lệch mạnh VÀ cùng hướng mới lên tiếng
• v12: 3 BÀN — LC79 (Hũ + MD5) + SUNWIN (API riêng, tự bootstrap lịch sử từ
  chuỗi "cau") · KEY THEO GAME: LC79 và Sunwin dùng key riêng, gọi nhầm → 403 ·
  GOVERNOR ỔN ĐỊNH: cấm mặc định, conf thấp acc30 đang thua → tự đóng cửa (CHỜ),
  chống lật loạn (hysteresis) · CHU KỲ làm lại theo NHỊP RUN (1 đáp án duy nhất,
  độ thuần ≥ 0.7 + backtest tự chấm < 50% thì tự ngừng phát tin) · ADMIN UI: nav
  nhóm, gói/key chọn game, badge Sunwin
• v13: ADMIN STUDIO — làm mới 100% giao diện /admin (rail + topbar + workspace,
  Ctrl+K palette, topbar sticky, kim chỉ nam 2 LOẠI KEY: LC79 = 1 key dùng chung
  2 bàn Hũ + MD5 · SUNWIN = 1 key 1 bàn, key mới không còn loại "all" trừ gói cũ
  tương thích) · Bán key 3 bước rõ ràng (Loại key → Thời hạn → Thông tin) ·
  Lịch sử từng bàn có theme riêng (Sunwin 🍒 màu cam) + KPI tách lượt gọi
  LC79/Sunwin · keylog + khách hàng đếm cả lượt gọi Sunwin
• v14: ADMIN STUDIO 2 — banner hero doanh thu (sparkline 14 ngày SVG), donut
  tỷ lệ thắng cho tổng quan + từng bàn, băng màu riêng theo bàn (Hũ mint /
  MD5 tím / Sunwin cam), bảng lịch sử zebra + hover, LỌC KEY THEO LOẠI
  (LC79 / Sunwin / key cũ all) ngay đầu trang Key, khối contract endpoint
  (✅/⛔) ngay ở bước chọn loại key, sidebar in rõ luật "mỗi game 1 key riêng"
• v15: ADMIN UI LÀM LẠI — bỏ toàn bộ icon ký tự/emoji, thay bằng bộ icon SVG
  (sprite inline, 46 symbol, sắc nét mọi độ phân giải, không phụ thuộc font);
  bố cục mới: rail nhóm chức năng + topbar trạng thái tự động + lưới KPI +
  thẻ "Bàn cược · tự động phân tích" (nhịp / độ thuần / backtest / dự đoán hiện tại
  lấy từ engine, tự cập nhật 25s) · trang Key có bộ lọc dạng segmented + thanh bulk ·
  Bán key 3 bước có stepper, gói tự lọc theo loại key · theme sáng/tối nhớ lựa chọn.
• v15.1: ADMIN_PASSWORD CHỈ lấy từ biến môi trường (không còn sinh ngẫu nhiên mỗi
  lần deploy), chặn dò mật khẩu (8 lần sai → khoá 15 phút), /admin/api/authinfo cho
  trang đăng nhập biết đã cấu hình hay chưa; sửa loạt lỗi: token admin không lưu,
  sắp xếp key/đơn hàng có thể crash khi thiếu ngày tạo, cảnh báo bàn lỗi trỏ sai trang,
  trùng id input trong form CTV, danh sách key không tự làm mới, mất giá trị ngày/giờ
  khi đổi gói, theme không được nạp lại sau khi tải trang.
• v16: ADMIN NỀN TRẮNG — data-theme mặc định "light" (nền trắng, nhớ lựa chọn
  sáng/tối) · meta theme-color trắng · media query ≤560px: KPI 2 cột,
  thẻ gọn, bảng chữ nhỏ → dùng tốt trên điện thoại lẫn PC · BẢNG PHIÊN: dòng
  WIN tô nền xanh, dòng LOSE tô nền đỏ + badge WIN/LOSE màu riêng để xem nhanh ·
  CHẾ ĐỘ KHÔNG-SKIP: Brain.predict không còn trả side=None (hết trạng thái CHỜ/
  skip) — conf chưa đạt ngưỡng thì vẫn ra 1 phía an toàn (giữ phía cũ → engine →
  phiếu đa số), tắt bằng biến môi trường NO_SKIP=0 · giữ nguyên gate thích nghi
  + hysteresis + backtest tự chấm để thuật toán ổn định lâu dài, tự phân tích
  và tự cập nhật 8s mỗi bàn.
• v16.1: CHỐNG KẸT PHÍA — sau khi thấy hệ đứng nguyên 1 phía (vd XỈU) dù cầu
  đang đảo liên tục: (1) đổi thứ tự ưu tiên NO-SKIP: phía ENGINE chốt trước,
  phía cũ chỉ là dự phòng; (2) siết hysteresis ép giữ phía 0.030 → 0.015;
  (3) thêm AUTO-FLIP: cùng phía thua 3 phiên liên tiếp (FLIP_AFTER, mặc định 3)
  → tự đảo chiều tức thì với nhãn [AUTO-FLIP] trong reasoning, không thể kẹt
  1 phía mãi nữa.
• v19: CHECK-ALL + XOÁ LỊCH SỬ MỖI BÀN — gộp bản security v17.1 (2FA TOTP,
  CSRF, audit log, phiên trượt, IP allowlist, khoá IP backoff luỹ thừa, thu hồi
  phiên, bảo mật headers mạnh) với chống cầu loạn v18 (EMA p_tai, cờ CẦU LOẠN
  trần tin 55%, đồng thuận chu kỳ điều chỉnh trọng số) · sửa bug: trang Bảo mật
  dùng class-table không tồn tại (tràn bảng trên mobile), auto phân tích dừng
  khi cuộn trang, mất thẻ Chu kỳ 3 tầng trên admin → trả lại đầy đủ ·
  TÍNH NĂNG MỚI: nút XOÁ LỊCH SỬ ở thẻ Bảng phiên của mỗi bàn
  (POST /admin/api/history/<code>/reset, yêu cầu đăng nhập + CSRF, có xác nhận,
  xoá ~ lịch sử chấm + file lưu + brain học lại từ đầu; phiên nguồn vẫn chạy
  bình thường, lịch sử tích luỹ lại từ đó).
• TITAN v1: THUẬT TOÁN MỚI 100% — viết lại từ đầu, KHÔNG lấy từ file app nào. Hội đồng 6 mô hình
  đọc DỮ LIỆU THẬT từ API mỗi phiên: RUN (bệt thực đo) · GAP (bệt đứt 1-2 rồi bệt tiếp, đo thật
  từ lịch sử) · ALT (đảo 1-1) · CYC (chu kỳ run) · NGRAM (trí nhớ ngữ cảnh 2-5 phiên) ·
  BIAS (bắt nhà cái chỉnh z-test). KHÔNG phía mặc định — hết dữ liệu mới dùng xác suất chuẩn
  3 xúc xắc (XỈU 51.39%) và ghi rõ là toán thuần. Tự học 2 tầng: mô hình sai nhiều bị ĐẢO
  phiếu, engine ăn dưới 50% thì tự hạ độ tin. Độ tin rải đều 55-70%, không ghim cứng.
  Giữ nguyên toàn bộ tính năng khác: auto cược, cược HŨ, khoá lãi/lỗ, soi cầu, chọn bàn...
"""
from __future__ import annotations
import os, re, json, time, math, random, secrets, hashlib, hmac, threading, base64, io, sys, logging, traceback
import collections, itertools, statistics, struct, uuid, urllib.parse
from collections import Counter, defaultdict, deque, OrderedDict
from datetime import datetime, timedelta, timezone
from functools import wraps
import requests
from flask import Flask, Response, jsonify, make_response, redirect, request, session
from werkzeug.exceptions import HTTPException

URLS  = {"hu":     os.getenv("API_URL_HU",     "https://wtx.tele68.com/v1/tx/sessions"),
         "md5":    os.getenv("API_URL_MD5",    "https://wtxmd52.tele68.com/v1/txmd5/sessions"),
         "sunwin": os.getenv("API_URL_SUNWIN", "https://eagles-bonds-builder-canyon.trycloudflare.com/sunwin/api/tx")}
NAMES = {"hu": "LC79 Hũ", "md5": "LC79 MD5", "sunwin": "Sunwin"}
# Game logic: mỗi GAME một loại key riêng (không dùng chung)
#   lc79   → 2 bàn Hũ + MD5   ·   sunwin → 1 bàn Sunwin
GAME_OF  = {"hu": "lc79", "md5": "lc79", "sunwin": "sunwin"}
GAMES    = {"lc79":   "LC79 · Hũ + MD5 (2 bàn)",
            "sunwin": "Sunwin (1 bàn)",
            "all":    "Tất cả các game"}
GAME_ICON = {"lc79": "🎲", "sunwin": "🍒", "all": "♾️"}

HIST_MAX  = 50
# Lịch sử bảng phiên CHỈ ghi phiên hệ thống đã dự đoán thật (live). Đặt SHOW_REPLAY=1 nếu muốn nạp thêm
# phiên "chấm lại" (backtest) từ dữ liệu nguồn khi khởi động — các dòng đó được gắn nhãn replay.
SHOW_REPLAY = os.getenv("SHOW_REPLAY", "0") == "1"
POLL_SEC  = 4
MIN_GAP   = 3
STALE_SEC = 8
# FIX BUG#2: helper đọc env an toàn — env var sai kiểu không còn làm crash lúc import
def _safe_env_float(name, dflt, lo, hi):
    try: v = float(os.getenv(name, str(dflt)) or dflt)
    except (TypeError, ValueError): v = dflt
    return max(lo, min(hi, v))
def _safe_env_int(name, dflt, lo, hi):
    try: v = int(float(os.getenv(name, str(dflt)) or dflt))
    except (TypeError, ValueError): v = dflt
    return max(lo, min(hi, v))
# FIX v17: cache env vars một lần khi khởi động thay vì đọc lại mỗi lần predict()
_CYCLE_WEIGHT = _safe_env_float("CYCLE_WEIGHT", 0.40, 0.05, 0.8)
_NO_SKIP      = os.getenv("NO_SKIP", "1").strip() != "0"
_FLIP_AFTER   = _safe_env_int("FLIP_AFTER", 3, 2, 10)

ICON       = {"win": "✅", "lose": "❌", "cho": "⏳", "skip": "⏸️"}
VN         = timezone(timedelta(hours=7))
STATE_FILE   = os.getenv("STATE_FILE",   "/tmp/paw_tx_toggles.json")
CFG_FILE     = os.getenv("CFG_FILE",     "/tmp/paw_tx_cfg.json")
HISTORY_FILE = os.getenv("HISTORY_FILE", "/tmp/paw_tx_history.json")
STORE_FILE   = os.getenv("STORE_FILE",   "/tmp/paw_tx_store.json")
BASE_URL       = os.getenv("BASE_URL", "https://apilc79-m-a-l-a-d-a-1.onrender.com")
# ── MẬT KHẨU ADMIN: CHỈ lấy từ biến môi trường ADMIN_PASSWORD trên Render.
# Không sinh mật khẩu ngẫu nhiên nữa (đổi mỗi lần deploy = không đăng nhập được).
# Nếu chưa set biến → /admin/login từ chối và báo rõ cần thêm biến, không mở cửa.
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "").strip()
if not ADMIN_PASSWORD:
    print("════════════════════════════════════════════════════", flush=True)
    print(" [ADMIN] CHƯA ĐẶT BIẾN ADMIN_PASSWORD", flush=True)
    print(" [ADMIN] Render → Environment → Add Environment Variable", flush=True)
    print(" [ADMIN] Key = ADMIN_PASSWORD · Value = mật khẩu bạn muốn → Save → redeploy", flush=True)
    print("════════════════════════════════════════════════════", flush=True)
else:
    print("[ADMIN] Đã nạp ADMIN_PASSWORD từ biến môi trường (%d ký tự)" % len(ADMIN_PASSWORD), flush=True)
ADMIN_KEY_PREFIX = os.getenv("ADMIN_API_PREFIX", "VT")

_history_lock = threading.Lock()

# ═══════════════════════════════════════════════════════════════════════════════
#  STORE v2: keys + packages + orders + settings  (JSON + Gist backup)
# ═══════════════════════════════════════════════════════════════════════════════
GIST_TOKEN = os.getenv("GIST_TOKEN", "")
GIST_ID    = os.getenv("GIST_ID",    "")
_store_lock = threading.Lock()
_backup_dirty = {"at": 0.0}
_call_dirty   = {"at": 0.0}

def _empty_store():
    return {"keys": {}, "packages": {}, "orders": {}, "settings": {}, "ctvs": {}, "ctvlog": [], "ctvpays": {},
            "admin_key": "",
            "meta": {"created": now_iso()}}

def _load_store():
    try:
        d = json.load(open(STORE_FILE, encoding="utf-8"))
        if isinstance(d, dict) and "keys" in d:
            d.setdefault("packages", {}); d.setdefault("orders", {}); d.setdefault("settings", {})
            d.setdefault("ctvs", {}); d.setdefault("ctvlog", []); d.setdefault("ctvpays", {})
            return d
    except Exception: pass
    if GIST_TOKEN and GIST_ID:
        try:
            r = requests.get(f"https://api.github.com/gists/{GIST_ID}",
                             headers={"Authorization": f"token {GIST_TOKEN}"}, timeout=(3, 8))
            raw = (r.json().get("files") or {}).get("paw_tx_store.json", {}).get("content")
            if raw:
                d = json.loads(raw)
                if isinstance(d, dict) and "keys" in d:
                    d.setdefault("packages", {}); d.setdefault("orders", {}); d.setdefault("settings", {})
                    d.setdefault("ctvs", {}); d.setdefault("ctvlog", []); d.setdefault("ctvpays", {})
                    json.dump(d, open(STORE_FILE, "w", encoding="utf-8"))
                    return d
        except Exception: pass
    return _empty_store()

def _gist_push(payload):
    if not (GIST_TOKEN and GIST_ID): return
    try:
        requests.patch(f"https://api.github.com/gists/{GIST_ID}",
                       headers={"Authorization": f"token {GIST_TOKEN}",
                                "Accept": "application/vnd.github+json"},
                       json={"files": {"paw_tx_store.json": {"content":
                             json.dumps(payload, ensure_ascii=False, separators=(",", ":"))}}},
                       timeout=(3, 8))
    except Exception: pass

def _backup_loop():
    while True:
        time.sleep(20)
        # FIX BUG#3: flush stat lượt gọi (touch_call) xuống đĩa mỗi 30s khi dirty
        if _call_dirty["at"] and time.time() - _call_dirty["at"] >= 30:
            _call_dirty["at"] = 0.0
            try: save_store()
            except Exception: pass
        if _backup_dirty["at"] and time.time() - _backup_dirty["at"] >= 10:
            _backup_dirty["at"] = 0.0
            try:
                with _store_lock:
                    snap = json.load(open(STORE_FILE, encoding="utf-8"))
                _gist_push(snap)
            except Exception: pass

def save_store(store=None):
    with _store_lock:
        tmp = STORE_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            # FIX BUG#4: tôn trọng tham số store nếu caller truyền snapshot dict
            payload = store if isinstance(store, dict) else STORE
            json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
            f.flush(); os.fsync(f.fileno())
        os.replace(tmp, STORE_FILE)
    _backup_dirty["at"] = time.time()

def now_iso(): return datetime.now(VN).replace(microsecond=0).isoformat()

STORE = _load_store()

def _gen_key(prefix="PAXU"):
    alpha = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    blk = lambda: "".join(secrets.choice(alpha) for _ in range(4))
    return f"{prefix.upper()}-{blk()}-{blk()}-{blk()}"

KEY_ALPHA = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"

def _dur_text(sec):
    """3600*30 -> '1 ngày 6 giờ'. None/0 -> vĩnh viễn."""
    if not sec: return "Vĩnh viễn"
    d, rem = divmod(int(sec), 86400); h = rem // 3600
    parts = ([f"{d} ngày"] if d else []) + ([f"{h} giờ"] if h else [])
    return " ".join(parts) or "dưới 1 giờ"

def _key_dur_sec(k):
    """Thời hạn (giây) của key; None = vĩnh viễn. Key cũ chỉ có duration_days vẫn chạy."""
    if "duration_sec" in k:
        v = k["duration_sec"]
        return int(v) if v else None      # None/0 = vĩnh viễn
    d = k.get("duration_days")
    return int(d) * 86400 if d else None

def _pkg_sec(p):
    return (int(p.get("days") or 0) * 86400 + int(p.get("hours") or 0) * 3600) or None

def _to_int(v, default=0):
    try: return max(0, int(float(str(v).strip())))
    except Exception: return default

def _new_key(kid, prefix, pk, name, note, order_id="", game="all"):
    now = time.time()
    return {"id": kid, "key": kid, "name": name, "role": "key", "status": "active",
            "package_id": pk["id"] if pk else "", "price": pk["price"] if pk else "",
            "duration_days": pk["days"] if pk else None,
            "created_at": now_iso(), "expires_ts": None, "expires_at": None,
            "max_devices": 1, "activated": False, "activated_at": None,
            "token": None, "note": note, "order_id": order_id,
            "game": game,
            "devices": {}, "calls_hu": 0, "calls_md5": 0, "calls_sunwin": 0, "last_call": None}

def _device_info(k, tok):
    return k.get("devices", {}).get(tok, {})

def key_status(k):
    exp = k.get("expires_ts")
    if k.get("status") == "banned": return "khóa"
    if exp and time.time() > exp: return "hết hạn"
    if not k.get("activated"): return "chưa kích hoạt"
    return "hoạt động"

def key_is_usable(k):
    if not k: return (False, "key không tồn tại")
    st = key_status(k)
    if st == "khóa": return (False, "key đã bị khóa")
    if st == "hết hạn": return (False, "key đã hết hạn — liên hệ admin gia hạn")
    if k.get("role") != "admin" and st == "chưa kích hoạt":
        return (False, "key chưa kích hoạt — vào " + BASE_URL + "/makey")
    return (True, "")

def key_allowed_codes(k):
    """v12: mỗi GAME một loại key riêng. Key admin/gói 'all' dùng mọi bàn."""
    if not isinstance(k, dict): return []
    if k.get("role") == "admin": return list(URLS)
    g = k.get("game") or "all"
    if g == "all": return list(URLS)
    return [c for c in URLS if GAME_OF.get(c) == g]

def key_access_ok(k, code):
    return code in key_allowed_codes(k)

def touch_call(k, tok, table):
    if k.get("role") == "admin": return
    f = "calls_" + table
    k[f] = int(k.get(f, 0)) + 1
    k["last_call"] = now_iso()
    dev = k.setdefault("devices", {}).get(tok)
    if dev:
        dev[f] = int(dev.get(f, 0)) + 1
        dev["last_call"] = now_iso()
    # FIX BUG#3: đánh dấu dirty — save_store() sẽ được flush định kỳ trong _backup_loop
    _call_dirty["at"] = time.time()

def _key_public(k):
    devs = [{"ten_thiet_bi": d.get("name", "Thiết bị") + " " + str(i + 1), "kich_hoat": d.get("activated_at"),
             "lan_cuoi_goi": d.get("last_call"), "luot_goi_hu": d.get("calls_hu", 0),
             "luot_goi_md5": d.get("calls_md5", 0), "luot_goi_sunwin": d.get("calls_sunwin", 0), "mo_ta": d.get("ua", ""),
             "da_gan": bool(d.get("device_id"))}
            for i, d in enumerate((k.get("devices") or {}).values())]
    pk = STORE["packages"].get(k.get("package_id") or "", {})
    return {"id": k["id"], "key": k["key"], "ten": k.get("name", ""),
            "trang_thai": key_status(k), "gia": k.get("price", ""),
            "goi": k.get("package_name") or (pk.get("name", "") if pk else ""),
            "game": k.get("game") or "all",
            "ten_game": GAMES.get(k.get("game") or "all", "Tất cả"),
            "thoi_han": _dur_text(_key_dur_sec(k)), "thoi_han_giay": _key_dur_sec(k),
            "han_bao_nhieu_ngay": k.get("duration_days"),
            "ngay_tao": k.get("created_at"), "ngay_het_han": k.get("expires_at"),
            "da_kich_hoat": bool(k.get("activated")), "ngay_kich_hoat": k.get("activated_at"),
            "gioi_han_thiet_bi": k.get("max_devices", 1), "thiet_bi": devs,
            "luot_goi_hu": k.get("calls_hu", 0), "luot_goi_md5": k.get("calls_md5", 0),
            "luot_goi_sunwin": k.get("calls_sunwin", 0),
            "don_hang": k.get("order_id", ""), "ghi_chu": k.get("note", ""),
            "loai": k.get("role", "key"), "by": k.get("by", "admin")}

def get_key_by_key(key): return STORE["keys"].get(key)
def get_key_by_token(tok):
    if not tok: return None
    for k in STORE["keys"].values():
        if k.get("token") == tok and tok: return k
    return None

def req_device_id():
    """Mã thiết bị: header X-Device-ID (ưu tiên) hoặc ?device= (dự phòng khi mạng chặn header lạ)."""
    return (request.headers.get("X-Device-ID") or request.args.get("device") or "").strip()

def device_check(k, tok, device_id):
    """BẮT BUỘC: request gọi API dự đoán phải kèm X-Device-ID đúng
    với thiết bị đã bind lúc kích hoạt. Không cho header rỗng vượt qua.
    Trả (True, "") nếu hợp lệ, ngược lại (False, lý do)."""
    if k.get("role") == "admin":
        return True, ""
    device_id = (device_id or "").strip()
    if not device_id:
        return False, "thiếu X-Device-ID — key đã gắn thiết bị, phải gửi đúng mã thiết bị"
    devs = k.get("devices") or {}
    dev = devs.get(tok)
    if not dev:
        return False, "key chưa gắn thiết bị — kích hoạt tại /makey trước"
    bound = dev.get("device_id")
    if not bound or (device_id.startswith("pw_") and not str(bound).startswith("pw_")):
        # Thiet bi cu (truoc khi co co che nay) chua co device_id ->
        # BAT BUOC phai gan ngay lan goi dau, khong cho qua tu do mai mai
        dev["device_id"] = device_id
        return True, ""
    if bound != device_id:
        return False, "sai thiết bị — key này đã gắn thiết bị khác"
    return True, ""

# ═══════════════════════════════════════════════════════════════════════════════
#  APP CORE
# ═══════════════════════════════════════════════════════════════════════════════
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY") or secrets.token_hex(32)
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Strict",
                  SESSION_COOKIE_SECURE=bool(os.getenv("RENDER") or os.getenv("COOKIE_SECURE") == "1"),
                  SESSION_COOKIE_NAME="paw_s", PERMANENT_SESSION_LIFETIME=timedelta(hours=10))
app.json.ensure_ascii = False
app.json.sort_keys    = False

@app.before_request
def cors_preflight():
    """Preflight (OPTIONS) PHẢI trả 204 ngay, không qua kiểm tra key/device.
    Trước đây OPTIONS đi vào api_predict → thiếu X-Device-ID → 401/403 → trình duyệt
    báo 'server chặn header X-Device-ID (CORS)'."""
    if request.method == "OPTIONS":
        return make_response("", 204)

@app.after_request
def add_cors(resp):
    if request.path.startswith("/admin"):          # admin: không CORS, header bảo mật đặt ở admin_headers
        resp.headers["Referrer-Policy"] = "no-referrer"
        return resp
    resp.headers["Access-Control-Allow-Origin"]  = "*"
    resp.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    req_h = request.headers.get("Access-Control-Request-Headers", "")
    base_h = "Content-Type, Accept, X-Requested-With, X-Device-ID, Authorization"
    resp.headers["Access-Control-Allow-Headers"] = (base_h + ", " + req_h) if req_h else base_h
    resp.headers["Access-Control-Expose-Headers"] = "Content-Type"
    resp.headers["Access-Control-Max-Age"]        = "86400"
    resp.headers["Access-Control-Allow-Private-Network"] = "true"
    resp.headers["Vary"] = "Origin, Access-Control-Request-Headers"
    if not request.path.startswith("/admin"):
        resp.headers["Cache-Control"] = "no-store"
    resp.headers["Referrer-Policy"] = "no-referrer"
    return resp

@app.errorhandler(Exception)
def on_error(e):
    code = e.code if isinstance(e, HTTPException) else 500
    msg  = e.description if isinstance(e, HTTPException) else "Lỗi máy chủ"
    return out({"ok": False, "loi": "http_%d" % code, "thong_bao": msg}, code)

def out(payload, status=200):
    compact = str(request.args.get("compact", "")) == "1"
    r = make_response(json.dumps(payload, ensure_ascii=False,
                                 indent=(0 if compact else 2),
                                 separators=((",", ":") if compact else None)), status)
    r.headers["Content-Type"] = "application/json; charset=utf-8"
    return r

_http = requests.Session()
_http.headers.update({"User-Agent": "Mozilla/5.0 (PAW-TX/6)", "Accept": "application/json"})

def parse_sessions(data):
    """Parser chung: nuôi cả nguồn cũ (id/dices/point) lẫn nguồn kiểu
    Sunwin (phien/xuc_xac(1..3)/tong/ket_qua). Trả về list phiên chuẩn hoá."""
    rows = data.get("list") if isinstance(data, dict) else data
    if rows is None and isinstance(data, dict) and ("phien" in data or "id" in data):
        rows = [data]                                   # API kiểu Sunwin trả 1 object
    got  = {}
    for it in rows or []:
        if not isinstance(it, dict): continue
        try:
            sid = None
            for kk in ("id", "phien"):
                if kk in it:
                    sid = int(it[kk]); break
            if sid is None: continue
            raw_dices = it.get("dices") if it.get("dices") is not None else it.get("xuc_xac")
            if raw_dices is None and all(kk in it for kk in ("xuc_xac1", "xuc_xac2", "xuc_xac3")):
                raw_dices = [it["xuc_xac1"], it["xuc_xac2"], it["xuc_xac3"]]
            dices = [int(x) for x in raw_dices[:3]] if isinstance(raw_dices, (list, tuple)) else []
            dice_ok = len(dices) == 3 and all(1 <= x <= 6 for x in dices)
            point = None
            if dice_ok: point = sum(dices)
            else:
                for kk in ("point", "tong"):
                    if it.get(kk) is not None:
                        try:
                            pv = int(it[kk])
                            if 3 <= pv <= 18: point = pv
                        except (TypeError, ValueError): pass
                        break
            # ket_qua ("Tài"/"Xỉu") là nguồn chuẩn nếu có, không thì suy từ điểm
            res = None
            kq = str(it.get("ket_qua", "") or "").strip().lower().replace("ỉ", "i")
            if kq in ("tai", "t"): res = "TAI"
            elif kq in ("xiu", "x"): res = "XIU"
            if res is None:
                if point is None: continue
                res = "TAI" if point >= 11 else "XIU"
            elif point is None:
                pass                                          # chỉ có kết quả (đủ cho engine.seq)
            got[sid] = {"id": sid, "dices": dices, "point": point, "result": res}
        except (KeyError, TypeError, ValueError):
            continue
    out_rows = [got[k] for k in sorted(got)]
    # BOOTSTRAP TỪ CHUỖI "CAU": nguồn chỉ nhận ~1 phiên nhưng kèm "cau" (VD
    # "TXXXXXTXTTXTXXT") → dựng lịch sử ảo để engine đủ dữ liệu ngay từ đầu.
    if isinstance(data, dict) and data.get("cau") and out_rows and len(out_rows) < 24:
        try:
            newest = out_rows[-1]; kq = newest["result"]
            ban_dau_cuoi = "T" if kq == "TAI" else "X"
            cau = [ch for ch in str(data["cau"]).upper() if ch in "TX"]
            if cau and (cau[-1] == ban_dau_cuoi or cau[0] == ban_dau_cuoi):
                # xác định chiều: đuôi chuỗi là phiên mới nhất (chuẩn), nếu không
                # khớp mà đầu chuỗi khớp thì chuỗi đang "mới nhất ở đầu"
                newest_first = (cau[-1] != ban_dau_cuoi and cau[0] == ban_dau_cuoi)
                body = cau[1:] if newest_first else cau[:-1]     # phần trước phiên mới nhất
                days = [{"id": newest["id"] - (j + 1), "dices": [], "point": None,
                         "result": "TAI" if ch == "T" else "XIU"}
                        for j, ch in enumerate(reversed(body))]
                days.reverse()                                    # id tăng dần
                have = {r["id"] for r in out_rows}
                out_rows = [d for d in days if d["id"] not in have] + out_rows
        except Exception: pass
    return out_rows

def fetch_sessions(url):
    r = _http.get(url, timeout=(3, 7)); r.raise_for_status()
    return parse_sessions(r.json())

FETCH = fetch_sessions

# ══════════════════════════════════════════════════════════════════════════════
#  BỘ NÃO THỰC CHIẾN — TITAN v1 · THUẬT TOÁN VIẾT MỚI 100% (không lấy từ file nào)
# ══════════════════════════════════════════════════════════════════════════════
#  MÔ HÌNH GAME (đúng bản chất Tài/Xỉu 3 xúc xắc):
#   · 3 viên xí ngầu random độc lập → P(TÀI) = 105/216 = 48.61%.
#   · Đa số phiên là RANDOM THẬT → không có "chiêu thắng", chỉ có ĐỌC CẦU ĐÚNG
#     bằng dữ liệu thật và BIẾT MÌNH ĐANG SAI ĐỂ TỰ SỬA.
#   · Nhà cái có thể chỉnh nhẹ → phát hiện bằng thống kê (z-test), bắt được thì
#     nghiêng theo, không bắt được thì KHÔNG BỊA lợi thế.
#   · KHÔNG có phía mặc định: mọi kèo do hội đồng mô hình bầu trên DỮ LIỆU THẬT
#     của phiên gần nhất; hết dữ liệu mới dùng xác suất chuẩn 3 xúc xắc
#     (P(XỈU) = 51.39%) và nói rõ đó là toán thuần, không phải "kèo".
#   · Độ tin RẢI ĐỀU trong dải 55–70% theo sức hội đồng, không ghim cứng.
#   · TỰ HỌC 2 TẦNG: (1) từng mô hình được chấm đúng/sai thật mỗi phiên, mô
#     hình đang SAI NHIỀU bị ĐẢO NGƯỢC phiếu; (2) độ tin bị HẠ theo tỉ lệ ăn
#     thật của chính engine.
#
#  6 MÔ HÌNH TITAN (mỗi hàm trả p_tai 0..1 hoặc None, độ mạnh 0..1, meta):
#   RUN   — bệt thực đo: xác suất bệt CHẠY TIẾP đo từ chính chuỗi
#   GAP   — "bệt đứt 1-2 rồi bệt tiếp": sau bệt dài, phía cũ quay lại trong
#           2 phiên bao nhiêu % (đo thật từ lịch sử)
#   ALT   — chế độ đảo 1-1: xen kẽ đủ dày thì đánh ngược phiên trước
#   CYC   — chu kỳ độ dài run: đang giữa run hay sắp đảo
#   NGRAM — trí nhớ ngữ cảnh 2-5 phiên: chuỗi này từng dẫn tới gì
#   BIAS  — bắt nhà cái chỉnh: lệch TÀI/XỈU vượt σ so với chuẩn 48.61%
# ══════════════════════════════════════════════════════════════════════════════

def _opp(side: str) -> str:
    return "XIU" if side == "TAI" else "TAI"

def _side_da_so_gan(seq: list):
    """CẤM MẶC ĐỊNH: side dự phòng LUÔN suy từ dữ liệu, không bao giờ trả
    hằng số — đa số các phiên đã có, hoà thì theo phiên gần nhất."""
    if not seq: return None
    _t = seq.count("TAI")
    if _t * 2 > len(seq): return "TAI"
    if _t * 2 < len(seq): return "XIU"
    return seq[-1]

def _run_lengths(seq: list) -> list:
    if not seq:
        return []
    runs, cur, cnt = [], seq[0], 1
    for v in seq[1:]:
        if v == cur:
            cnt += 1
        else:
            runs.append(cnt)
            cur, cnt = v, 1
    runs.append(cnt)
    return runs

def _last_run(seq: list):
    if not seq:
        return ("", 0)
    cur, cnt = seq[-1], 1
    for v in reversed(seq[:-1]):
        if v == cur:
            cnt += 1
        else:
            break
    return (cur, cnt)

def _wilson(h, n, z=1.645):
    if n <= 0: return 0.0, 1.0
    p = h / n; d = 1 + z * z / n
    c = p + z * z / (2 * n); m_ = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - m_) / d, (c + m_) / d

def _la_goi_y(h, n, min_n=20):
    """Quy tắc duy nhất: chỉ kết luận khi KHOẢNG TIN CẬY nằm hẳn một phía của 50%."""
    if n < min_n: return "CHƯA ĐỦ MẪU", "cần ≥ %d phiên (đang %d)" % (min_n, n)
    lo, hi = _wilson(h, n)
    if lo > 0.5:  return "THEO", "ăn %.0f%% (%d/%d), chắc ≥ %.0f%%" % (h / n * 100, h, n, lo * 100)
    if hi < 0.5:  return "BẺ", "chỉ ăn %.0f%% (%d/%d), chắc ≤ %.0f%% → đánh NGƯỢC lại" % (h / n * 100, h, n, hi * 100)
    return "NGANG MAY RỦI", "ăn %.0f%% (%d/%d), chưa lệch khỏi 50%% — đừng tăng tiền" % (h / n * 100, h, n)

def _la_group(rows, keyf, order=None):
    g = {}
    for r in rows:
        k = keyf(r)
        if k is None: continue
        a = g.setdefault(k, [0, 0]); a[1] += 1; a[0] += 1 if r["win"] else 0
    out = []
    for k in (order or sorted(g)):
        if k not in g: continue
        h, n = g[k]; kq, gc = _la_goi_y(h, n)
        out.append({"nhom": k, "n": n, "an": h, "ty_le": round(h / n * 100, 1), "khuyen_nghi": kq, "ghi_chu": gc})
    return out

def luat_an(brain, pk_now=None):
    rows = list(getattr(brain, "calib", []))
    n = len(rows); h = sum(1 for r in rows if r["win"])
    kq, gc = _la_goi_y(h, n)
    res = {"so_phien_do": n, "tong": {"ty_le": round(h / n * 100, 1) if n else None, "khuyen_nghi": kq, "ghi_chu": gc}}
    bk = [(50, 54), (55, 59), (60, 64), (65, 70)]        # khớp dải độ tin CALIBRATED 50–70
    def kb(r):
        for a, b_ in bk:
            if a <= r["conf"] <= b_: return "%d–%d%%" % (a, b_)
        return "%d–%d%%" % bk[-1] if r["conf"] > bk[-1][1] else "%d–%d%%" % bk[0]
    res["theo_do_tin"] = _la_group(rows, kb, ["%d–%d%%" % x for x in bk])
    res["nguong"] = []                                   # "khi tin ≥ T% thì ăn bao nhiêu"
    for T in (58, 60, 62, 64, 66, 68, 70):
        sub = [r for r in rows if r["conf"] >= T]
        if len(sub) >= 8:
            hh = sum(1 for r in sub if r["win"]); k2, g2 = _la_goi_y(hh, len(sub))
            res["nguong"].append({"tin_tu": T, "n": len(sub), "ty_le": round(hh / len(sub) * 100, 1), "khuyen_nghi": k2})
    res["theo_che_do"] = _la_group(rows, lambda r: r["che_do"])
    res["theo_so_tang_dong_thuan"] = _la_group(rows, lambda r: "%d/3 tầng" % r["n_tang"], ["0/3 tầng", "1/3 tầng", "2/3 tầng", "3/3 tầng"])
    res["theo_cau"] = _la_group(rows, lambda r: r["regime"])
    res["theo_chuoi_thua"] = _la_group(rows, lambda r: ("sau thắng/đầu" if r["ls"] == 0 else "sau thua 1" if r["ls"] == 1 else "sau thua 2+"),
                                       ["sau thắng/đầu", "sau thua 1", "sau thua 2+"])
    res["theo_luat"] = sorted(_la_group(rows, lambda r: r["luat"]), key=lambda x: -x["n"])[:6]
    res["theo_phia"] = _la_group(rows, lambda r: "dự đoán " + r["side"])
    # mẹo cho phiên HIỆN TẠI: nhóm độ tin + nhóm chế độ đang áp dụng
    if isinstance(pk_now, dict) and pk_now.get("side") in ("TAI", "XIU"):
        cf = int(pk_now.get("confidence") or 0)
        fake = {"conf": cf}
        key = kb(fake); a = next((x for x in res["theo_do_tin"] if x["nhom"] == key), None)
        cd = (pk_now.get("governor") or {}).get("che_do"); b2 = next((x for x in res["theo_che_do"] if x["nhom"] == cd), None)
        parts = []; vote = []
        for lab, x in (("độ tin " + key, a), ("chế độ " + str(cd), b2)):
            if x and x["khuyen_nghi"] in ("THEO", "BẺ"):
                vote.append(x["khuyen_nghi"]); parts.append("%s: %s (%s)" % (lab, x["khuyen_nghi"], x["ghi_chu"]))
            elif x: parts.append("%s: %s" % (lab, x["khuyen_nghi"].lower()))
        if "BẺ" in vote and "THEO" not in vote:   mt = "BẺ"
        elif "THEO" in vote and "BẺ" not in vote: mt = "THEO"
        elif vote:                                mt = "MÂU THUẪN"
        else:                                     mt = "CHƯA RÕ"
        res["meo_hien_tai"] = {"du_doan_he": pk_now["side"], "do_tin": cf, "khuyen_nghi": mt,
                               "danh_cho": (("ĐÁNH NGƯỢC " + _opp(pk_now["side"])) if mt == "BẺ" else (("ĐÁNH THEO " + pk_now["side"]) if mt == "THEO" else "đừng tăng tiền")),
                               "chi_tiet": parts}
    res["luu_y"] = ("Chỉ kết luận THEO/BẺ khi khoảng tin cậy 90% lệch hẳn khỏi 50% và đủ ≥20 phiên. "
                    "Nhiều nhóm cùng xét nên thỉnh thoảng sẽ có nhóm lệch do ngẫu nhiên — ưu tiên nhóm có n lớn, và kiểm tra lại sau vài chục phiên.")
    return res


# ── Helper nhịp run (dùng bởi _eng_windows / analyze_cau) ─────────────────────
def _c2_runs(b):
    r = []
    for x in b:
        if r and r[-1][0] == x: r[-1][1] += 1
        else: r.append([x, 1])
    return r

def _eng_windows(b):
    """3 chu kỳ 4 / 13 / 24 phiên: mỗi chu kỳ gọi tên loại cầu + phía nghiêng."""
    out = []
    for ten, w in (("NGẮN", 4), ("TRUNG", 13), ("DÀI", 24)):
        x = b[-w:]
        if len(x) < 3: continue
        n = len(x); t = sum(x); R = [r[1] for r in _c2_runs(x)]
        alt = sum(1 for i in range(1, n) if x[i] != x[i - 1]) / (n - 1); mx = max(R); maj = max(t, n - t) / n
        if alt >= 0.8: loai, ph = "1-1", 1 - x[-1]
        elif mx >= max(3, round(n * 0.6)): loai, ph = "BỆT", x[-1]
        elif maj >= 0.7: loai, ph = "NGHIÊNG", 1 if t * 2 > n else 0
        elif mx <= 2 and 0.45 <= alt < 0.8: loai, ph = "NHỊP 2", (x[-1] if R[-1] < 2 else 1 - x[-1])
        else: loai, ph = "HỖN HỢP", (None if t * 2 == n else (1 if t * 2 > n else 0))
        out.append({"tang": ten, "w": w, "loai": loai, "tai": t, "xiu": n - t, "alt": round(alt, 2),
                    "phia": None if ph is None else ("TAI" if ph else "XIU"),
                    "hanh_dong": None if ph is None else ("THEO" if ph == x[-1] else "BẺ")})
    return out

# ══════════════════════════════════════════════════════════════════════════════
#   6. BIAS     — cân bằng TÀI/XỈU trượt dài hạn (bắt nhà cái chỉnh nhẹ)
# ════════════════════════════════════════════════════════════════════════════════
import math
from collections import deque

_TT_LOGIT_LO = -4.0                                    # chặn logit để không bùng số
_TT_P_MIN, _TT_P_MAX = 0.44, 0.56                      # trần sàn p(TÀI) sau trộn


def _tt_logit(p):
    p = max(0.02, min(0.98, float(p)))
    z = math.log(p / (1.0 - p))
    return max(_TT_LOGIT_LO, min(-_TT_LOGIT_LO, z))


def _tt_sigmoid(z):
    z = max(-30.0, min(30.0, float(z)))
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))
    ez = math.exp(z)
    return ez / (1.0 + ez)


def _tt_runs(b):
    """Danh sách run [phía, độ dài, chỉ_số_kết_thúc] theo thứ tự thời gian."""
    out = []
    if not b:
        return out
    st, ln = b[0], 1
    for i in range(1, len(b)):
        if b[i] == st:
            ln += 1
        else:
            out.append([st, ln, i - 1])
            st, ln = b[i], 1
    out.append([st, ln, len(b) - 1])
    return out


def _tt_cur_run(b):
    """(phía, độ dài) của run đang chạy."""
    if not b:
        return 0, 0
    c = 1
    for i in range(len(b) - 2, -1, -1):
        if b[i] == b[-1]:
            c += 1
        else:
            break
    return b[-1], c


def _tt_shrink(ph, tot, cap):
    """Co xác suất thực đo về 50% khi còn ít mẫu (tot = số mẫu đo được)."""
    k = min(1.0, tot / float(cap))
    return 0.5 + (ph - 0.5) * k


# ── MÔ HÌNH 1: RUN — hazard bệt thực đo ─────────────────────────────────────────
def _tt_m_run(b):
    n = len(b)
    if n < 12:
        return None, 0.0, ""
    s, c = _tt_cur_run(b)
    cont = tot = 0
    run = 1
    for i in range(1, n):
        run = run + 1 if b[i] == b[i - 1] else 1
        if run == c and i + 1 < n:
            tot += 1
            if b[i + 1] == b[i]:
                cont += 1
    if tot < 6:
        return None, 0.0, ""
    ph = _tt_shrink(cont / float(tot), tot, 30.0)
    p_tai = ph if s else (1.0 - ph)
    stg = 0.18 + min(0.55, abs(ph - 0.5) * 3.0 + min(0.2, c * 0.04))
    return p_tai, stg, "bệt %d %s · thực đo: chạy tiếp %d%% (%d mẫu)" % (
        c, "TÀI" if s else "XỈU", round(ph * 100), tot)


# ── MÔ HÌNH 2: GAP — "bệt đứt 1-2 rồi bệt tiếp" ────────────────────────────────
def _tt_m_gap(b):
    n = len(b)
    if n < 18:
        return None, 0.0, ""
    s, c = _tt_cur_run(b)
    if c > 2:
        return None, 0.0, ""                           # đang bệt dài → RUN phụ trách
    rs = _tt_runs(b)
    if len(rs) < 3:
        return None, 0.0, ""
    prev = rs[-2]                                      # bệt vừa kết thúc [phía, dài, cuối]
    pside, plen, pend = prev[0], prev[1], prev[2]
    if plen < 3:
        return None, 0.0, ""
    hit = tot = 0
    for k in range(len(rs) - 2):
        s0, l0, e0 = rs[k]
        if s0 == pside and l0 >= plen and e0 + 2 <= n - 1:
            tot += 1
            if b[e0 + 1] == s0 or b[e0 + 2] == s0:
                hit += 1
    if tot < 6:
        return None, 0.0, ""
    ph = _tt_shrink(hit / float(tot), tot, 25.0)
    p_tai = ph if pside else (1.0 - ph)
    stg = 0.2 + min(0.6, abs(ph - 0.5) * 2.5)
    return p_tai, stg, "sau bệt %d %s: đứt %d phiên — phía cũ quay lại trong 2 phiên %d%% (%d mẫu)" % (
        plen, "TÀI" if pside else "XỈU", c, round(ph * 100), tot)


# ── MÔ HÌNH 3: ALT — chế độ đảo 1-1 ────────────────────────────────────────────
def _tt_m_alt(b):
    n = len(b)
    if n < 14:
        return None, 0.0, ""
    w = b[-14:]
    alt = sum(1 for i in range(1, len(w)) if w[i] != w[i - 1]) / float(len(w) - 1)
    if alt < 0.62:
        return None, 0.0, ""
    p = 0.5 + min(0.06, (alt - 0.62) * 0.12 + 0.02)
    p_tai = (1.0 - p) if b[-1] else p                  # ngược phiên trước
    return p_tai, min(0.65, (alt - 0.55) * 2.2), "xen kẽ %d%%/14 phiên → đánh đảo" % round(alt * 100)


# ── MÔ HÌNH 4: CYC — chu kỳ độ dài run ─────────────────────────────────────────
def _tt_m_cyc(b):
    n = len(b)
    if n < 20:
        return None, 0.0, ""
    rs = _tt_runs(b)
    lens = [r[1] for r in rs[:-1]]                     # chỉ run HOÀN THÀNH
    if len(lens) < 6:
        return None, 0.0, ""
    best_sc, best_L = 0.0, 0
    for L in (2, 3, 4):
        if len(lens) < L * 2:
            continue
        ok = tot = 0
        for i in range(len(lens) - 1, L - 1, -1):
            if i - L < 0:
                break
            tot += 1
            if tot > 14:
                break
            if lens[i] == lens[i - L]:
                ok += 1
        if tot >= 6:
            sc = ok / float(tot)
            if sc > best_sc:
                best_sc, best_L = sc, L
    if best_L == 0 or best_sc < 0.66:
        return None, 0.0, ""
    exp_len = lens[-best_L]                            # độ dài run kế theo chu kỳ
    s, c = _tt_cur_run(b)
    if c < exp_len:
        p_tai, hanh = (1.0 if s else 0.0) + 0.0, "TIẾP"
        ph = 0.5 + min(0.06, (best_sc - 0.66) * 0.12)
        p_tai = ph if s else (1.0 - ph)
        meta = "chu kỳ run %s (khớp %d%%) · run hiện tại %d < kỳ vọng %d → chạy tiếp" % (
            "-".join(str(x) for x in lens[-best_L:]), round(best_sc * 100), c, exp_len)
    else:
        ph = 0.5 + min(0.06, (best_sc - 0.66) * 0.12)
        p_tai = (1.0 - ph) if s else ph
        meta = "chu kỳ run %s (khớp %d%%) · run hiện tại %d ≥ kỳ vọng %d → sắp đảo" % (
            "-".join(str(x) for x in lens[-best_L:]), round(best_sc * 100), c, exp_len)
    return p_tai, 0.2 + min(0.5, (best_sc - 0.6) * 1.8), meta


# ── MÔ HÌNH 5: NGRAM — trí nhớ ngữ cảnh 2-5 phiên ──────────────────────────────
def _tt_m_ngram(b):
    for k in (5, 4, 3, 2):
        if len(b) < k + 12:
            continue
        ctx = tuple(b[-k:])
        a1 = a0 = 4                                    # Laplace 4/4
        for i in range(k, len(b)):
            if tuple(b[i - k:i]) == ctx:
                if b[i]:
                    a1 += 1
                else:
                    a0 += 1
        N = (a1 + a0) - 8
        if N >= 10:
            ph = a1 / float(a1 + a0)
            if abs(ph - 0.5) >= 0.09:
                ph = _tt_shrink(ph, N, 40.0)
                return ph, min(0.6, abs(ph - 0.5) * 2.4), (
                    "ngữ cảnh %d phiên: %d mẫu lịch sử → %.0f%% ra TÀI" % (
                        k, N, round(ph * 100)))
    return None, 0.0, ""


# ── MÔ HÌNH 6: BIAS — cân bằng trượt dài hạn (bắt nhà cái chỉnh nhẹ) ───────────
def _tt_m_bias(b):
    n = len(b)
    if n < 60:
        return None, 0.0, ""
    w = b[-60:]
    t = sum(w)
    z = (t / 60.0 - 0.4861) / (0.5 / math.sqrt(60.0))  # chuẩn P(TÀI)=48.61% 3d6
    if abs(z) < 1.8:
        return None, 0.0, ""
    p = 0.5 + min(0.05, (abs(z) - 1.8) * 0.02)
    p_tai = p if t >= 30 else (1.0 - p)
    return p_tai, min(0.5, abs(z) / 6.0), "60 phiên: TÀI %d/60 (%.1fσ so với chuẩn 48.6%%)" % (t, z)


_TT_MODELS = (("RUN", _tt_m_run), ("GAP", _tt_m_gap), ("ALT", _tt_m_alt),
              ("CYC", _tt_m_cyc), ("NGRAM", _tt_m_ngram), ("BIAS", _tt_m_bias))


class _Core:
    """Kho dữ liệu thô của 1 bàn: chuỗi kết quả, chuỗi tổng điểm, chuỗi thua."""
    def __init__(self):
        self.seq = []; self.sums = []; self.loss_streak = 0
    def push(self, rows):
        for r in rows:
            self.seq.append(r["result"])
            if r.get("point") is not None: self.sums.append(r["point"])
        del self.seq[:-600]; del self.sums[:-600]
    def update(self, pred_side, actual_side, pk=None):
        self.loss_streak = 0 if pred_side == actual_side else self.loss_streak + 1

class Brain:
    """BỘ NÃO 1 BÀN — TITAN v1. Giữ nguyên hợp đồng cũ: observe / predict / learn."""
    WARMUP = 6    # hội đồng 6 mô hình bật từ 6 phiên dữ liệu thật

    def __init__(self):
        self.engine = _Core()
        self.history = deque(maxlen=500); self.points = deque(maxlen=500); self._seen_ids = set()
        self._last_prediction = None; self.last_cycle = None
        self.loss_streak = 0; self.win_streak = 0
        self.hit = deque(maxlen=120); self.pred_sides = deque(maxlen=120)
        self.calib = deque(maxlen=400); self.cal = deque(maxlen=120)
        self.bits = deque(maxlen=600); self.t = 0
        self.sessions = deque(maxlen=600)
        # ── TITAN v1: trí nhớ tự học ──
        self.m_acc = {nm: deque(maxlen=50) for nm, _f in _TT_MODELS}   # từng mô hình đúng/sai thật
        self.eng_hit = deque(maxlen=120)                               # engine tổng đúng/sai thật
        self.hit_tier = {"A": deque(maxlen=100), "C": deque(maxlen=100)}
        self.t_last_side = None

    # ── nuôi dữ liệu ──
    def observe(self, row):
        if not isinstance(row, dict): return False
        try: sid = int(row.get("id"))
        except (TypeError, ValueError): return False
        result = str(row.get("result", "")).strip().upper()
        if sid in self._seen_ids or result not in ("TAI", "XIU"): return False
        point = None
        try:
            point = int(row.get("point"))
            if not 3 <= point <= 18: return False
        except (TypeError, ValueError): pass
        self._seen_ids.add(sid)
        try:
            lp = self._last_prediction
            if lp and lp.get("n_at") == self.t and isinstance(lp.get("dcp"), dict):
                # TITAN: chấm ĐÚNG/SAI thật từng mô hình + engine tổng trên phiên vừa ra
                for nm, vs in (lp["dcp"].get("votes") or []):
                    d = self.m_acc.get(nm)
                    if d is not None and vs in ("TAI", "XIU"):
                        d.append(1 if vs == result else 0)
                if lp.get("side") in ("TAI", "XIU"):
                    self.eng_hit.append(1 if lp["side"] == result else 0)
                self._last_prediction = None
        except Exception: pass
        bit = 1 if result == "TAI" else 0
        self.t += 1
        self.bits.append(bit); self.history.append(bit)
        if point is not None: self.points.append(point)
        s = {"id": sid, "resultTruyenThong": result, "dices": row.get("dices", [])}
        if point is not None: s["point"] = point
        self.sessions.append(s)
        self.engine.push([{"result": result, "point": point, "dices": row.get("dices", [])}])
        return True

    # ── dự đoán phiên kế tiếp: hội đồng 6 mô hình TITAN ──
    def predict(self):
        seq = list(self.engine.seq); n = len(seq); b = list(self.bits)
        last = b[-1] if b else None
        rl = _last_run(seq)[1] if seq else 0
        w12 = b[-12:]
        alt = sum(1 for i in range(1, len(w12)) if w12[i] != w12[i - 1]) / max(1, len(w12) - 1)
        mr12 = max(_run_lengths(seq[-12:])) if seq else 0

        rows = []; votes = []
        for nm, fn in _TT_MODELS:
            try: p, stg, meta = fn(b)
            except Exception: p, stg, meta = None, 0.0, ""
            if p is None:
                rows.append((nm, None, 0.0, 0.0, meta)); continue
            side2 = "TAI" if p >= 0.5 else "XIU"
            # ── TỰ HỌC tầng 1: chấm bằng độ chính xác THẬT của chính mô hình ──
            d = self.m_acc.get(nm); rel = 1.0; inv = False
            if d is not None and len(d) >= 20:
                rate = sum(d) / float(len(d))
                if rate < 0.45:
                    inv = True; rel = 0.9                    # đang sai nhiều → đảo chiều phiếu
                elif rate < 0.52:
                    rel = 0.45                               # chưa chứng minh gì → giảm tiếng
                else:
                    rel = 1.0 + min(0.6, (rate - 0.52) * 2.5)
            if inv:
                p = 1.0 - p
                side2 = "XIU" if side2 == "TAI" else "TAI"
            w = max(0.05, float(stg)) * rel
            votes.append((nm, side2))
            rows.append((nm, p, w, stg, meta + (" · ↔đảo phiếu (đang sai nhiều)" if inv else "")))

        # ── trộn log-odds có trọng số ──
        zsum = wsum = 0.0
        for nm, p2, w2, stg2, meta2 in rows:
            if p2 is None: continue
            zsum += w2 * _tt_logit(p2); wsum += w2
        p = _tt_sigmoid(zsum / wsum) if wsum > 0 else 0.5

        # ── warmup: chưa đủ dữ liệu thì theo ĐA SỐ dữ liệu có thật, không mặc định ──
        warm = False
        if n < self.WARMUP:
            warm = True
            if n:
                maj = sum(b)
                side = "TAI" if maj * 2 >= n else "XIU"
                p = 0.5 + min(0.05, 0.01 + abs(maj - n / 2.0) / float(n) * 0.05)
            else:
                # CHƯA CÓ PHIÊN NÀO: xác suất chuẩn 3 xúc xắc công bằng (XỈU 51.39%)
                # — toán thuần, ghi rõ, không phải kèo mặc định
                side = "XIU"; p = 0.514
        else:
            side = "TAI" if p >= 0.5 else "XIU"

        # ── chống lật kèo vô nghĩa: tín hiệu đổi còn quá yếu thì giữ phía cũ ──
        if not warm and self.t_last_side in ("TAI", "XIU") and abs(p - 0.5) < 0.006:
            side = self.t_last_side
        self.t_last_side = side

        # ── độ tin: rải đều 55-70%, bị HẠ nếu engine đang ăn dưới 50% ──
        agree = sum(1 for (_nm, s2) in votes if s2 == side)
        agreement = (agree / float(len(votes))) if votes else 0.0
        strength = min(1.0, (abs(p - 0.5) / 0.06) * 0.7 + agreement * 0.3)
        hits = list(self.eng_hit)
        if len(hits) >= 25:
            hr = sum(hits) / float(len(hits))
            if hr < 0.5:
                strength *= max(0.35, 1.0 - (0.5 - hr) * 3.0)
        conf = int(round(55.0 + 15.0 * max(0.0, min(1.0, strength))))
        muc_danh = "A" if (not warm and conf >= 62 and len(votes) >= 3 and agreement >= 0.5) else "C"

        regime = "ĐẢO" if alt >= 0.62 else ("BỆT" if (n and rl >= 3) else "LẪN")
        acc, n_ev = self._eval()

        # ── góc nhìn cho UI: từng mô hình bỏ phiếu gì, trọng số bao nhiêu ──
        goc_nhin = []
        for nm, p2, w2, stg2, meta2 in rows:
            if p2 is None: continue
            goc_nhin.append({"nhom": "TITAN", "ten": nm, "mo_ta": meta2 or ("mạnh %.0f%%" % (stg2 * 100)),
                             "acc": (round(sum(self.m_acc[nm]) / float(len(self.m_acc[nm])), 2) if len(self.m_acc.get(nm) or []) >= 5 else None),
                             "n": len(self.m_acc.get(nm) or []), "trong_so": round(w2, 3),
                             "phia": "TAI" if p2 >= 0.5 else "XIU", "p_tai": round(p2, 4)})
        parts = ["%s→%s (%s)" % (nm, ("T" if p2 >= 0.5 else "X") if p2 is not None else "im", meta2 or "thiếu căn cứ")
                 for nm, p2, w2, stg2, meta2 in rows]
        why = "TITAN v1 · hội đồng: " + " · ".join(parts)
        if warm:
            why = "TITAN v1 · WARMUP (%d phiên) — theo đa số dữ liệu thật, hội đồng bật từ %d phiên" % (n, self.WARMUP)
        if muc_danh == "A":
            why += " · MỨC ĐÁNH: A — ĐÁNG ĐÁNH"
        else:
            why += " · MỨC ĐÁNH: C — QUAN SÁT, đánh nhẹ hoặc bỏ"

        # ── chỉ số ổn định dài hạn ──
        _ps = [x for x in self.pred_sides if x in ("TAI", "XIU")]
        _flips = sum(1 for i in range(1, len(_ps)) if _ps[i] != _ps[i - 1])
        _keep = int(round(100 * (1 - _flips / (len(_ps) - 1)))) if len(_ps) >= 2 else None
        _maxkeep = 0; _curk = 0
        for i in range(len(_ps)):
            _curk = _curk + 1 if i and _ps[i] == _ps[i - 1] else 1
            if _curk > _maxkeep: _maxkeep = _curk
        on_dinh = {"so_lenh": len(_ps), "lat_keo": _flips, "giu_phia": _keep, "chuoi_giu_dai_nhat": _maxkeep}

        pl, nhom_b = self._pl_nhom(sum_h=(self.engine.sums[-1] if self.engine.sums else None), run_len=rl)
        _acc_a = (round(100 * sum(self.hit_tier["A"]) / len(self.hit_tier["A"])) if len(self.hit_tier["A"]) >= 5 else None)
        _acc_c = (round(100 * sum(self.hit_tier["C"]) / len(self.hit_tier["C"])) if len(self.hit_tier["C"]) >= 5 else None)

        c_v32 = {"cau": {"ten": "TITAN %s" % regime, "phia": side,
                         "trang_thai": "RÕ" if muc_danh == "A" else "THAM KHẢO",
                         "streak": rl, "hit": (round(sum(self.hit) / len(self.hit) * 100) if self.hit else None),
                         "n": len(self.hit), "do_ro": round(abs(p - 0.5) * 2, 3),
                         "hanh_dong": "THEO" if side == ("TAI" if last else "XIU") else "BẺ"},
                 "phu": [], "ung_vien": [], "chu_ky": {"nhan_dien": 12, "phu": 120},
                 "so_mau": len(votes), "nhan": "hội đồng 6 mô hình TITAN",
                 "do_do": {"xen_ke": round(alt, 2), "bet_max": mr12, "tai_12": sum(w12), "xiu_12": len(w12) - sum(w12)}}
        cau_nhanh = {"cau": c_v32["cau"]}
        cau_chon = {"cau_chon": None, "chu_ky": _eng_windows(b)}
        _rls = _run_lengths(seq)
        cyc = {"da_du_du_lieu": n >= 12, "tangs": [{"tang": t_["tang"], "window": t_["w"], "chu_ky": t_["loai"],
                                                    "phia": t_["phia"], "mo_ta": "%s %dp: T %d/X %d" % (t_["tang"], t_["w"], t_["tai"], t_["xiu"])}
                                                   for t_ in _eng_windows(b)],
               "side": side, "p_tai": round(p, 4), "dong_thuan": int(agree), "so_tang_chot": len(votes),
               "cau_so": "-".join(str(int(x)) for x in _rls[-10:]) if _rls else "—",
               "goc_nhin": goc_nhin, "cau_nhanh": cau_nhanh, "mo_ta": why, "quet_cau": None, "kiem_dinh": None}
        self.last_cycle = cyc

        voted_t = sum(1 for g in goc_nhin if g["phia"] == "TAI"); voted_x = len(goc_nhin) - voted_t
        result = {"side": side, "confidence": conf, "p_tai": round(p, 4), "lean": side, "bo_phien": False, "tham_khao": False,
                  "reasoning": "%s %s%% | p(Tài)=%.1f%% | %s" % (side, conf, p * 100, why),
                  "cau_v32": c_v32, "cau_nhanh": cau_nhanh, "cau_chon": cau_chon,
                  "module": {"tong": 6, "dang_dung": len(votes), "tham_khao": 0, "da_tat": 6 - len(votes),
                             "ten_da_tat": [nm for nm, p2, w2, stg2, meta2 in rows if p2 is None],
                             "manh_nhat": sorted(goc_nhin, key=lambda g: -g["trong_so"])[:5]},
                  "huong": (("THEO" if side == ("TAI" if last else "XIU") else "BẺ") if (side and last is not None) else None),
                  "chuoi": "".join("T" if x == "TAI" else "X" for x in seq[-24:]),
                  "experts": {g["ten"]: g["trong_so"] for g in goc_nhin}, "expert_sides": {g["ten"]: g["phia"] for g in goc_nhin},
                  "signal_detail": {}, "goc_nhin": goc_nhin, "forced_skip": False, "cau_loan": regime == "LẪN", "dong_thuan_chu_ky": int(agree),
                  "regime": regime, "khung_da_phien": [], "chu_ky_3_tang": cyc,
                  "loss_streak": self.engine.loss_streak, "run_len": rl, "acc30": acc, "on_dinh": on_dinh,
                  "kiem_dinh": None, "muc_danh": muc_danh, "ty_le_loai_keo": {"A": _acc_a, "C": _acc_c},
                  "total_signals": len(goc_nhin), "models_voted_tai": voted_t, "models_voted_xiu": voted_x,
                  "evaluation": self._evaluation(n_ev, acc), "baseline_side": None, "baseline_p_tai": None, "pl": pl, "nhom": nhom_b,
                  "hard_reset": False, "inverse_mode": False,
                  "governor": {"che_do": ("WARMUP" if warm else ("BIÊN ĐỦ" if muc_danh == "A" else "QUAN SÁT")),
                               "suc_manh": round(abs(p - 0.5) * 2, 4), "acc30": acc, "he_so_hieu_chinh": 1.0,
                               "ly_do": "TITAN v1: hội đồng 6 mô hình đọc dữ liệu thật · mô hình sai nhiều bị đảo phiếu · độ tin rải 55-70% theo sức hội đồng và bị hạ theo tỉ lệ ăn thật"},
                  "no_edge": muc_danh != "A", "dcp": {"p_tai": p, "predict": side, "votes": votes, "agreement": agreement,
                                                      "regime": regime, "ex_rows": rows, "skip": False},
                  "dcp_tier": muc_danh, "n_at": self.t, "cand": None, "qc_pred": None,
                  "skip_reason": (None if n >= self.WARMUP else "warmup")}
        self._last_prediction = result
        return result

    # ── học sau khi có kết quả ──
    def learn(self, pk, y: bool):
        if not isinstance(pk, dict) or pk.get("side") not in ("TAI", "XIU"): return
        actual = "TAI" if y else "XIU"; won = pk["side"] == actual
        try:
            lu = ((pk.get("cau_v32") or {}).get("cau") or {}).get("ten") or "—"
            self.calib.append({"conf": int(pk.get("confidence") or 0), "che_do": (pk.get("governor") or {}).get("che_do") or "—",
                               "n_tang": int(pk.get("dong_thuan_chu_ky") or 0), "regime": pk.get("regime") or "—",
                               "ls": int(self.loss_streak), "luat": lu, "side": pk["side"], "win": bool(won)})
        except Exception: pass
        self.engine.update(pk["side"], actual, pk)
        self.hit.append(1 if won else 0); self.pred_sides.append(pk["side"])
        try: self.hit_tier["A" if pk.get("muc_danh") == "A" else "C"].append(1 if won else 0)
        except Exception: pass
        self.loss_streak = 0 if won else self.loss_streak + 1; self.win_streak = 1 if won else 0

    def _eval(self):
        hits = list(self.hit)
        return (None, 0) if not hits else (round(sum(hits) / len(hits), 4), len(hits))
    def _evaluation(self, n_ev, acc):
        return {"n": n_ev, "accuracy_30": acc, "random_baseline": 0.5, "has_evidence": n_ev >= 20, "warning": ("Chưa đủ dữ liệu" if n_ev < 20 else None)}
    def _pl_nhom(self, sum_h=None, run_len=0):
        nhom = (("L" if sum_h <= 9 else "M" if sum_h <= 11 else "H") if sum_h is not None else None)
        acc, _ = self._eval()
        return ({"so_phien": len(self.engine.seq), "tong_truoc": sum_h, "nhom": nhom, "bệt": run_len, "p_tai_diem": None, "p_tai_nhom": None},
                {"loss_streak": self.engine.loss_streak, "hard_reset": False, "loss_tu_hoc": (round(1.0 - acc, 4) if acc is not None else None), "loss_thuat_toan": None})
def _cau_so_str(seq, limit=10):
    r = _run_lengths(list(seq)[-max(1, limit * 3):])
    return "-".join(str(int(x)) for x in r[-limit:]) if r else "—"


# ══════════════════════════════════════════════════════════════════════════════
#  ENTRY + REPLAY — giữ nguyên hợp đồng cũ
# ══════════════════════════════════════════════════════════════════════════════
def entry(row, pk, win, live=False):
    """Một dòng lịch sử: phiên đã ra + dự đoán đã đưa ra cho phiên đó."""
    du = pk.get("side") if isinstance(pk, dict) else None
    if du not in ("TAI", "XIU"):
        status = "skip"
    else:
        status = "win" if win else "lose"
    return {"phien": row["id"], "du_doan": du, "ket_qua": row["result"],
            "xuc_xac": list(row.get("dices") or []), "tong": row["point"],
            "trang_thai": status, "icon": ICON.get(status, ""),
            "live": bool(live),
            "conf": pk.get("confidence") if isinstance(pk, dict) else None}

REPLAY_WARMUP = 12   # số phiên tối thiểu trước khi bắt đầu chấm điểm lại

def replay(rows):
    """Dựng lại Brain từ danh sách phiên cũ: dự đoán TRƯỚC, học SAU (giống lúc
    chạy thật). Trailing (predict → observe → learn)."""
    brain = Brain()
    entries = []
    for row in rows:
        if len(brain.history) >= REPLAY_WARMUP:
            try:
                pk = brain.predict()
            except Exception:
                pk = None
            if isinstance(pk, dict) and pk.get("side") in ("TAI", "XIU"):
                win = pk["side"] == row["result"]
                brain.observe(row)
                brain.learn(pk, row["result"] == "TAI")
                entries.append(entry(row, pk, win, False))
            else:
                brain.observe(row)
        else:
            brain.observe(row)
    return brain, entries
# ── Trạng thái từng bàn ────────────────────────────────────────────────────────
class Table:
    def __init__(self, code):
        self.code = code; self.name = NAMES[code]; self.url = URLS[code]
        self.enabled = True; self.lock = threading.Lock(); self.reset()
        self.load_history()

    def reset(self):
        self.ready = False; self.brain = None
        self.hist  = deque(maxlen=HIST_MAX); self.last = None; self.pending = None
        self.last_id = 0; self.fetch_ts = 0.0; self.ok_ts = 0.0
        self.err = ""; self.ms = 0; self.n_fetch = 0

    def load_history(self):
        try:
            with _history_lock:
                with open(HISTORY_FILE, "r", encoding="utf-8") as f: store = json.load(f)
            rows = store.get(self.code, []) if isinstance(store, dict) else []
            if isinstance(rows, list):
                good = [x for x in rows if isinstance(x, dict) and (SHOW_REPLAY or x.get("live"))]
                self.hist = deque(good[-HIST_MAX:], maxlen=HIST_MAX)
        except (OSError, ValueError, TypeError): self.hist = deque(maxlen=HIST_MAX)

    def hist_list(self):
        for _ in range(6):
            try: return list(self.hist)
            except RuntimeError: time.sleep(0.005)
        return []

    def save_history(self):
        try:
            with _history_lock:
                try:
                    with open(HISTORY_FILE, "r", encoding="utf-8") as f: store = json.load(f)
                    if not isinstance(store, dict): store = {}
                except (OSError, ValueError, TypeError): store = {}
                store[self.code] = list(self.hist)[-HIST_MAX:]
                tmp = HISTORY_FILE + ".tmp"
                with open(tmp, "w", encoding="utf-8") as f:
                    json.dump(store, f, ensure_ascii=False, separators=(",", ":"))
                    f.flush(); os.fsync(f.fileno())
                os.replace(tmp, HISTORY_FILE)
        except OSError as e: self.err = "Lỗi lưu JSON: %s" % str(e)[:100]

    def refresh(self, force=False, block=True, rebuild=False):
        if not self.lock.acquire(blocking=block): return
        try:
            if not force and self.ready and time.time() - self.fetch_ts < MIN_GAP: return
            self.fetch_ts = time.time(); t0 = time.time()
            try: rows = FETCH(self.url)
            except Exception as e:
                self.err = "%s: %s" % (type(e).__name__, str(e)[:120]); return
            if not rows: self.err = "Upstream trả danh sách rỗng"; return
            self.ms = int((time.time() - t0) * 1000); self.err = ""
            self.ok_ts = time.time(); self.n_fetch += 1
            try: self.apply(rows, rebuild)
            except Exception as e:
                import traceback; traceback.print_exc()
                self.err = "apply %s: %s" % (type(e).__name__, str(e)[:120])
        finally: self.lock.release()

    def apply(self, rows, rebuild=False):
        rows = sorted((r for r in (rows or []) if isinstance(r, dict) and "id" in r), key=lambda r: int(r["id"]))
        if not rows: self.err = "Nguồn dữ liệu không có phiên hợp lệ"; return
        newest = rows[-1]["id"]
        if rebuild or not self.ready or newest < self.last_id or rows[0]["id"] > self.last_id + 1:
            rolled_back = bool(self.ready and newest < self.last_id)   # ID nguồn bị reset → lịch sử cũ vô nghĩa
            self.brain, replay_entries = replay(rows)
            if rolled_back:
                self.hist.clear(); self.save_history()
            if SHOW_REPLAY and replay_entries:
                have = {h.get("phien") for h in self.hist}
                add = []
                for e in replay_entries[-HIST_MAX:]:
                    if e.get("phien") not in have: e["replay"] = True; add.append(e)
                if add:
                    merged = sorted(list(self.hist) + add, key=lambda h: h.get("phien") or 0)[-HIST_MAX:]
                    self.hist = deque(merged, maxlen=HIST_MAX); self.save_history()
            self.last = {"phien": newest, "xuc_xac": rows[-1]["dices"], "tong": rows[-1]["point"], "ket_qua": rows[-1]["result"], "du_doan": None, "trang_thai": "khong"}
            self.last_id = newest; self.ready = True; self._pend(); return

        for row in (r for r in rows if r["id"] > self.last_id):
            pd = self.pending
            is_live = bool(pd and pd["phien"] == row["id"])
            pk = pd["pk"] if is_live else self.brain.predict()
            du = pk.get("side") if isinstance(pk, dict) else None
            valid_prediction = du in ("TAI", "XIU")
            win = (du == row["result"]) if valid_prediction else None
            # FIX v17: observe TRƯỚC (nạp kết quả thực vào engine), rồi mới learn
            # Trước đây: learn → observe → loss_streak tính sai vì seq chưa có phiên mới
            self.brain.observe(row)
            if valid_prediction:
                self.brain.learn(pk, row["result"] == "TAI")
            if is_live:
                self.hist.append(entry(row, pk, win, True)); self.save_history()
            status = "skip" if not valid_prediction else ("win" if win else "lose")
            self.last = {"phien": row["id"], "xuc_xac": row["dices"], "tong": row["point"], "ket_qua": row["result"], "du_doan": du, "trang_thai": status}
            self.last_id = row["id"]; self.pending = None
        self._pend()

    def _pend(self):
        try:
            pk = self.brain.predict()
        except Exception:
            import traceback; traceback.print_exc()          # lỗi bất ngờ trong engine KHÔNG được làm bàn rơi vào CHỜ
            _sq = list(self.brain.engine.seq)
            _sd = _side_da_so_gan(_sq) or "TAI"
            pk = {"side": _sd, "confidence": 50, "p_tai": 0.5, "reasoning": "Engine gặp lỗi tạm thời, dự theo đa số phiên gần nhất", "tham_khao": True}
        self.pending = {"phien": self.last_id + 1, "du_doan": pk["side"], "do_tin_cay": pk["confidence"], "conf": pk["confidence"], "p_tai": pk["p_tai"], "reasoning": pk.get("reasoning", ""), "loss_streak": pk.get("loss_streak", 0), "run_len": pk.get("run_len", 0), "acc30": pk.get("acc30"), "pk": pk}

TABLES = {c: Table(c) for c in URLS}

# ═══════════════════════════════════════════════════════════════════════════════
#  AUTO PHÂN TÍCH CẦU — chạy NGẦM mỗi khi bàn có phiên mới (không cần mở admin / gọi API)
#  1) đo trạng thái cầu cho phiên kế tiếp   2) khi phiên đó ra kết quả → TỰ CHẤM đúng/sai
#  3) lưu bảng điểm thật theo từng trạng thái (ỔN / SẮP GÃY / …) → biết module thực sự đáng tin tới đâu
# ═══════════════════════════════════════════════════════════════════════════════
CS_STAT_FILE = os.path.join(os.path.dirname(os.path.abspath(HISTORY_FILE)), "cau_state_stat.json")
_cs_lock = threading.Lock()

def _cs_stat_load(code):
    try:
        with open(CS_STAT_FILE, "r", encoding="utf-8") as f: d = json.load(f)
        s = d.get(code)
        if isinstance(s, dict) and "tong" in s: return s
    except Exception: pass
    return {"tong": 0, "dung": 0, "theo": {}, "gan": [], "tu": now_iso()}

def _cs_stat_save():
    try:
        with _cs_lock:
            d = {c: getattr(t, "cs_stat", None) for c, t in TABLES.items() if getattr(t, "cs_stat", None)}
            tmp = CS_STAT_FILE + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f: json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
            os.replace(tmp, CS_STAT_FILE)
    except Exception: pass

def _cs_auto(t):
    eng = getattr(getattr(t, "brain", None), "engine", None)
    seq = list(getattr(eng, "seq", []) or [])
    if not seq: return
    if getattr(t, "cs_stat", None) is None: t.cs_stat = _cs_stat_load(t.code)
    st = t.cs_stat; prev = getattr(t, "cs_live", None); last = t.last or {}
    if prev and prev.get("phia") and not prev.get("da_cham") and prev.get("cho_phien") == last.get("phien") and last.get("ket_qua") in ("TAI", "XIU"):
        ok = 1 if prev["phia"] == last["ket_qua"] else 0
        prev["da_cham"] = True; st["tong"] += 1; st["dung"] += ok
        d = st["theo"].setdefault(prev.get("trang_thai", "?"), [0, 0]); d[0] += 1; d[1] += ok
        st["gan"] = (st.get("gan") or [])[-99:] + [ok]
        _cs_stat_save()
    new = cau_state(seq); new["cho_phien"] = (t.last_id or 0) + 1; new["luc"] = now_iso(); new["da_cham"] = False
    t.cs_live = new

def _cs_pub(t):
    """Dữ liệu gọn đưa lên admin: trạng thái cầu hiện tại + bảng điểm thật đã tự chấm."""
    s = getattr(t, "cs_live", None) or {}; st = getattr(t, "cs_stat", None) or _cs_stat_load(t.code)
    lo, hi = _cs_wilson(st["dung"], st["tong"]); g = st.get("gan") or []
    keep = ("ten", "tuoi", "trang_thai", "phia", "ly_do", "con_lai", "cau_ke_tiep", "p_tiep", "n_mau", "cho_phien", "luc", "du_lieu", "ghi_chu")
    return {"state": {k: s.get(k) for k in keep},
            "stat": {"tong": st["tong"], "dung": st["dung"], "ty_le": round(100.0 * st["dung"] / st["tong"], 1) if st["tong"] else None,
                     "lo": round(lo * 100, 1), "hi": round(hi * 100, 1), "gan": len(g), "gan_dung": sum(g),
                     "theo": {k: v for k, v in (st.get("theo") or {}).items()}}}

_orig_pend = Table._pend
def _pend_auto(self):
    _orig_pend(self)
    try: _cs_auto(self)
    except Exception: pass
Table._pend = _pend_auto

def stats(items):
    w = sum(1 for h in items if h.get("trang_thai") == "win")
    l = sum(1 for h in items if h.get("trang_thai") == "lose")
    skipped = sum(1 for h in items if h.get("trang_thai") == "skip")
    total = w + l
    return {"win": w, "lose": l, "skip": skipped,
            "ty_le": round(w * 100.0 / total, 1) if total else 0.0}
def _cau_number_sequence(brain, limit=12):
    """Chuỗi số độ dài các nhịp liên tiếp, chỉ trả số, ví dụ 1-2-1."""
    values = list(getattr(brain, "history", []))[-limit:]
    if not values:
        return "—"
    runs = []
    current = values[0]
    count = 1
    for value in values[1:]:
        if value == current:
            count += 1
        else:
            runs.append(count)
            current, count = value, 1
    runs.append(count)
    return "-".join(str(n) for n in runs)

def view_main(t):
    # FIX BUG#1: guard None — t.last / t.pending có thể chưa được nạp (trước lần refresh đầu)
    last = t.last or {}
    pd   = t.pending or {}
    if not last:
        return {"ok": True, "ban": t.name, "phien_truoc": None,
                "phien_hien_tai": None, "lich_su": [],
                "thong_ke": stats(t.hist_list()), "cap_nhat": now_iso(),
                "canh_bao": "Chưa có dữ liệu phiên đầu tiên"}
    items = t.hist_list()
    if items and last and items[-1].get("phien") == last.get("phien"): items = items[:-1]
    phien_truoc = {"phien": last.get("phien"), "xuc_xac": last.get("xuc_xac"), "tong": last.get("tong"), "ket_qua": last.get("ket_qua"), "du_doan": last.get("du_doan"), "trang_thai": last.get("trang_thai"), "icon": ICON.get(last.get("trang_thai"), "")}
    prediction_side = pd.get("du_doan")
    phien_hien_tai = {
        "phien": pd.get("phien"),
        "du_doan": prediction_side,
        "do_tin_cay": pd.get("do_tin_cay"),
        "trang_thai": "TÁC ĐỘNG (auto)" if prediction_side else "ĐANG PHÂN TÍCH",
        "cau_loan": bool((pd.get("pk") or {}).get("cau_loan")),
        "dong_thuan_chu_ky": (pd.get("pk") or {}).get("dong_thuan_chu_ky"),
        "cau": _cau_number_sequence(t.brain),
        "cau_chon": (pd.get("pk") or {}).get("cau_chon"), "module": (pd.get("pk") or {}).get("module"),
        "cau_v32": (pd.get("pk") or {}).get("cau_v32"), "huong": (pd.get("pk") or {}).get("huong"),
        "bo_phien": bool((pd.get("pk") or {}).get("bo_phien")), "lean": (pd.get("pk") or {}).get("lean"), "ly_do": (pd.get("pk") or {}).get("reasoning"), "chuoi": (pd.get("pk") or {}).get("chuoi"),
        "ket_qua": None,
        "icon": "🔴" if prediction_side == "TAI" else "🔵" if prediction_side == "XIU" else "—",
        "cap_nhat": now_iso(),
    }
    lich_su = [{"phien": h["phien"], "du_doan": h["du_doan"], "ket_qua": h["ket_qua"], "trang_thai": h["trang_thai"], "icon": h["icon"]} for h in items[-5:][::-1]]
    res = {"ok": True, "ban": t.name, "phien_truoc": phien_truoc, "phien_hien_tai": phien_hien_tai, "lich_su": lich_su, "thong_ke": stats(t.hist_list()), "cap_nhat": now_iso()}
    if t.err: res["canh_bao"] = "Nguồn dữ liệu lỗi, đang dùng dữ liệu gần nhất"
    try: res["cau_nhanh"] = ((pd or {}).get("pk") or {}).get("cau_nhanh"); res["cau_v32"] = ((pd or {}).get("pk") or {}).get("cau_v32")
    except Exception: pass
    try: res["goc_nhin"] = ((pd or {}).get("pk") or {}).get("goc_nhin")
    except Exception: pass
    try: res["luat_an"] = luat_an(t.brain, (pd or {}).get("pk"))
    except Exception: pass
    if pd and pd.get("pk"):
        pkd = pd["pk"]; pl = pkd.get("pl") or {}; nh = pkd.get("nhom") or {}
        res["tu_hoc"] = {"cua_so": 50, "so_phien": pl.get("so_phien"), "tong_truoc": pl.get("tong_truoc"), "nhom_tong": pl.get("nhom"), "bet": pl.get("bệt"), "p_tai_tu_diem": pl.get("p_tai_diem"), "p_tai_theo_nhom": pl.get("p_tai_nhom"), "acc30": pkd.get("acc30"), "loss_tu_hoc": nh.get("loss_tu_hoc"), "loss_thuat_toan": nh.get("loss_thuat_toan"), "trong_so_tu_hoc": 1.0, "governor": pkd.get("governor"), "evaluation": pkd.get("evaluation")}
    return res

def view_history(t, limit):
    _hl = [h for h in t.hist_list() if h.get("trang_thai") in ("win", "lose")]   # dòng NGHỈ/SKIP cũ còn lưu trong file lịch sử → không hiện nữa
    items = _hl[::-1][:limit]
    return {"ok": True, "ban": t.name, "tong": len(items), "thong_ke": stats(_hl), "cap_nhat": now_iso(), "lich_su": [{"phien": h["phien"], "du_doan": h["du_doan"], "ket_qua": h["ket_qua"], "xuc_xac": h["xuc_xac"], "tong": h["tong"], "trang_thai": h["trang_thai"], "icon": h["icon"], "live": h["live"], "conf": h.get("conf")} for h in items]}

# ── Background Poller ──────────────────────────────────────────────────────────
# ═══════════════════════════════════════════════════════════════════════════════
#  BOOT: KEY-ADMIN + GÓI MẶC ĐỊNH
# ═══════════════════════════════════════════════════════════════════════════════
if not STORE.get("admin_key") or STORE["admin_key"] not in STORE["keys"]:
    akey = _gen_key(ADMIN_KEY_PREFIX)
    STORE["admin_key"] = akey
    STORE["keys"][akey] = {"id": "adm-" + akey, "key": akey, "name": "ADMIN-CONSOLE",
                           "role": "admin", "status": "active", "price": "0",
                           "package_id": "", "duration_days": None, "created_at": now_iso(),
                           "expires_ts": None, "expires_at": None, "max_devices": 9,
                           "note": "auto", "order_id": "", "activated": True,
                           "activated_at": now_iso(), "token": None,
                           "devices": {}, "calls_hu": 0, "calls_md5": 0, "last_call": None}
    save_store()

# v12 MIGRATION: mọi key/gói cũ gắn GAME (mặc định "all" = dùng cả LC79 + Sunwin)
for _k in STORE["keys"].values():
    if "game" not in _k: _k["game"] = "all"
for _p in STORE["packages"].values():
    if not _p.get("game"): _p["game"] = "all"

TPL_PRETTY = (
    "✅ THANH TOÁN THÀNH CÔNG\n"
    "━━━━━━━━━━━━━━━━\n"
    "Cảm ơn {name} đã ủng hộ PAW 💙\n\n"
    "🔑 KEY:  {key}\n"
    "📦 Gói:  {package}\n"
    "⏳ Thời hạn:  {duration}\n"
    "💰 Thanh toán:  {price}\n"
    "🧾 Mã đơn:  {order}\n"
    "━━━━━━━━━━━━━━━━\n"
    "📲 CÁCH KÍCH HOẠT\n"
    "1️⃣ Mở tool: {tool_url}\n"
    "2️⃣ Dán key vào ô KÍCH HOẠT\n"
    "3️⃣ Bấm kích hoạt → vào dùng luôn 🍀\n\n"
    "⚠️ Hạn tính từ lúc kích hoạt · 1 key = 1 thiết bị\n"
    "🆘 Hỗ trợ: {support}")
TPL_SHORT = (
    "✅ {name} ơi, key của bạn đây\n"
    "🔑 {key}\n"
    "📦 {package} · ⏳ {duration} · 💰 {price}\n"
    "👉 Dán key vào ô KÍCH HOẠT: {tool_url}\n"
    "🆘 {support}")
TPL_MIN = "🔑 {key}\n⏳ {duration}\nKích hoạt tại: {tool_url}"
TPL_HOADON = (
    "🧾 HOÁ ĐƠN ĐIỆN TỬ\n"
    "┌─────────────────────\n"
    "│ Mã đơn   : {order}\n"
    "│ Khách    : {name}\n"
    "│ Gói      : {package}\n"
    "│ Thời hạn : {duration}\n"
    "│ Thanh toán: {price}\n"
    "├─────────────────────\n"
    "│ 🔑 KEY: {key}\n"
    "└─────────────────────\n"
    "✅ ĐÃ THANH TOÁN · Cảm ơn {name}!\n\n"
    "👉 Kích hoạt: {tool_url}\n"
    "🆘 Hỗ trợ: {support}")
TPL_VIP = (
    "╔══════════════════╗\n"
    "   👑  PAW VIP ACCESS  👑\n"
    "╚══════════════════╝\n"
    "Chào {name}, đơn {order} đã xác nhận ✅\n\n"
    "🔑  {key}\n\n"
    "💎 Gói: {package}\n"
    "⏳ Hạn dùng: {duration}\n"
    "💰 Đã thanh toán: {price}\n\n"
    "▸ Mở tool → dán key → bấm KÍCH HOẠT\n"
    "▸ Link: {tool_url}\n"
    "▸ CSKH: {support}")
TPL_THAN_THIEN = (
    "Dạ em gửi {name} key nè 🥰\n\n"
    "🔑 {key}\n"
    "📦 {package} · {duration}\n\n"
    "Cách dùng: mở {tool_url} rồi dán key vào ô KÍCH HOẠT là chạy luôn ạ 🍀\n"
    "Có gì cứ nhắn em: {support} 💙")
TPL_NEON = (
    "⚡️ ━━━ PAW · KEY MỚI ━━━ ⚡️\n"
    "👤 {name}\n"
    "🔑 {key}\n"
    "▰▰▰▰▰▰▰▰▰▰▰▰▰▰\n"
    "📦 {package}\n"
    "⏱ {duration}\n"
    "💳 {price}\n"
    "🧾 {order}\n"
    "▰▰▰▰▰▰▰▰▰▰▰▰▰▰\n"
    "🚀 Kích hoạt: {tool_url}\n"
    "💬 {support}")
TPL_HUONG_DAN = (
    "✅ THANH TOÁN THÀNH CÔNG — {order}\n\n"
    "Cảm ơn {name}! Key của bạn:\n"
    "🔑 {key}\n\n"
    "📋 THÔNG TIN\n"
    "• Gói: {package}\n"
    "• Thời hạn: {duration}\n"
    "• Thanh toán: {price}\n\n"
    "📲 HƯỚNG DẪN\n"
    "1. Mở {tool_url}\n"
    "2. Dán key vào ô KÍCH HOẠT\n"
    "3. Bấm KÍCH HOẠT, chờ vào game\n\n"
    "⚠️ LƯU Ý\n"
    "• 1 key chỉ dùng cho 1 thiết bị\n"
    "• Hạn tính từ lúc kích hoạt\n"
    "• Không chia sẻ key cho người khác\n\n"
    "🆘 Hỗ trợ: {support}")
TPL_BAO_HANH = (
    "🎉 KEY CỦA {name} ĐÂY!\n"
    "🔑 {key}\n"
    "━━━━━━━━━━━━━━\n"
    "📦 {package} ({duration})\n"
    "🛡 Bảo hành trong suốt thời hạn gói\n"
    "🔁 Đổi thiết bị: nhắn {support}\n"
    "━━━━━━━━━━━━━━\n"
    "👉 {tool_url}")
TPL_DONG = "🔑 {key} | 📦 {package} | ⏳ {duration} | 💰 {price} | 🧾 {order} | 👉 {tool_url}"
TPL_TRANG_TRONG = (
    "Thông tin key — {order}\n"
    "—\n"
    "Khách hàng: {name}\n"
    "Key: {key}\n"
    "Gói: {package}\n"
    "Thời hạn: {duration}\n"
    "Giá: {price}\n"
    "—\n"
    "Kích hoạt tại {tool_url}\n"
    "Hỗ trợ: {support}")
TPL_CAM_ON = (
    "💙 CẢM ƠN {name} ĐÃ TIN TƯỞNG PAW 💙\n\n"
    "Đơn {order} đã thanh toán thành công ✅\n"
    "━━━━━━━━━━━━━━━━\n"
    "🔑 {key}\n"
    "📦 {package} · ⏳ {duration}\n"
    "━━━━━━━━━━━━━━━━\n"
    "1️⃣ {tool_url}\n"
    "2️⃣ Dán key → KÍCH HOẠT\n"
    "3️⃣ Vào game, chúc {name} nhiều may mắn 🍀\n\n"
    "🆘 {support}")
# ── 14 MẪU MỚI · KHUNG KÝ HIỆU ĐẸP CHO TELEGRAM ──────────────────────────────
TPL_ROYAL = (
    "┏━━━━━━━━━━━━━━━━━━┓\n"
    "  👑 PAW · ROYAL ACCESS 👑\n"
    "┗━━━━━━━━━━━━━━━━━━┛\n"
    "👤 Khách : {name}\n"
    "🧾 Đơn   : {order}\n"
    "─────────────────\n"
    "🔑 KEY · {key}\n"
    "💎 Gói · {package}\n"
    "⏳ Hạn · {duration}\n"
    "💰 TT · {price}\n"
    "─────────────────\n"
    "▸ Kích hoạt: {tool_url}\n"
    "▸ Hỗ trợ  : {support}\n"
    "« Trân trọng cảm ơn quý khách! »")
TPL_SA0 = (
    "★━━━━━━━━━━━━━━━━━━★\n"
    "  ⭐ PAW · KEY ĐƯỢC CHẤP NHẬN ⭐\n"
    "★━━━━━━━━━━━━━━━━━━★\n"
    "Cảm ơn {name} đã thanh toán ✅\n\n"
    "🔑 Key: {key}\n"
    "📦 {package} · ⏳ {duration} · 💰 {price}\n"
    "🧾 {order}\n\n"
    "★━━━━━━━━━━━━━━━━━━★\n"
    "📲 Kích hoạt: {tool_url}\n"
    "🆘 Hỗ trợ: {support}")
TPL_DIAMOND = (
    "◆◇◆◇◆◇◆◇◆◇◆◇◆◇◆◇◆◇◆\n"
    "      💎 PAW DIAMOND 💎\n"
    "◆◇◆◇◆◇◆◇◆◇◆◇◆◇◆◇◆◇◆\n"
    "👤 {name} · 🧾 {order}\n\n"
    "🔑 KEY: {key}\n\n"
    "💎 Gói: {package}\n"
    "⏱ Thời hạn: {duration}\n"
    "💵 Thanh toán: {price}\n\n"
    "◆◇◆◇◆◇◆◇◆◇◆◇◆◇◆◇◆◇◆\n"
    "👉 Kích hoạt ngay: {tool_url}\n"
    "📞 Hỗ trợ: {support}")
TPL_HOT = (
    "🔥🔥🔥 PAW HOT DEAL 🔥🔥🔥\n"
    "╔══════════════════════╗\n"
    "👤 Khách: {name}\n"
    "🧾 Đơn: {order}\n"
    "🔑 KEY: {key}\n"
    "📦 Gói: {package}\n"
    "⏳ Hạn: {duration}\n"
    "💰 TT: {price}\n"
    "╚══════════════════════╝\n"
    "⚡ Vào {tool_url} dán key là cháy 🔥\n"
    "💬 Hỗ trợ 24/7: {support}")
TPL_TIM = (
    "💖 ───────────────── 💖\n"
    "   CẢM ƠN {name} ĐÃ ỦNG HỘ\n"
    "💖 ───────────────── 💖\n"
    "🔑 {key}\n"
    "📦 {package} · ⏳ {duration}\n"
    "💰 {price} · 🧾 {order}\n"
    "💖 ───────────────── 💖\n"
    "👉 Kích hoạt: {tool_url}\n"
    "💙 Hỗ trợ: {support}")
TPL_CAFE = (
    "☕ ┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄ ☕\n"
    "Dạ chào {name}, đơn {order} đã xong nha ✅\n\n"
    "🔑 {key}\n\n"
    "☕ Gói {package} dùng {duration}, giá {price}\n"
    "☕ Mở {tool_url} dán key là dùng được liền\n"
    "Có gì cần hỗ trợ cứ nhắn: {support}")
TPL_MATRIX = (
    "▛▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▜\n"
    "  ▌ PAW · ACCESS KEY ▐\n"
    "▙▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▟\n"
    "┃ 👤 {name}\n"
    "┃ 🧾 {order}\n"
    "┣━━━━━━━━━━━━━━\n"
    "┃ 🔑 {key}\n"
    "┣━━━━━━━━━━━━━━\n"
    "┃ 📦 {package}\n"
    "┃ ⏱ {duration}\n"
    "┃ 💳 {price}\n"
    "▛▀▀▀▀▀▀▀▀▀▀▀▀▀▀▜\n"
    "┃ ▶ {tool_url}\n"
    "┃ ✆ {support}\n"
    "▙▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▟")
TPL_KHOI = (
    "▁▂▃▄▅▆▇█ THÀNH CÔNG █▇▆▅▄▃▂▁\n"
    "✅ Đơn {order} · Khách {name}\n\n"
    "🔑 KEY: {key}\n"
    "📦 {package} | ⏳ {duration} | 💰 {price}\n\n"
    "▁▂▃▄▅▆▇█ PAW TX █▇▆▅▄▃▂▁\n"
    "📲 {tool_url}\n"
    "🆘 {support}")
TPL_XANH = (
    "🌿••••••••••••••••••🌿\n"
    "     HOÁ ĐƠN XANH · PAW\n"
    "🌿••••••••••••••••••🌿\n"
    "🌱 Khách: {name}\n"
    "🌱 Đơn: {order}\n"
    "━━━━━━━━━━━━━━━━\n"
    "🔑 {key}\n"
    "🌿 {package} · {duration}\n"
    "💸 {price}\n"
    "━━━━━━━━━━━━━━━━\n"
    "🍀 Kích hoạt: {tool_url}\n"
    "🌿 Hỗ trợ: {support}")
TPL_VUONG = (
    "⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢\n"
    "   ✔ PAW · KEY ACTIVE\n"
    "⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢\n"
    "▪️ Khách : {name}\n"
    "▪️ Đơn   : {order}\n"
    "▪️ Key   : {key}\n"
    "▪️ Gói   : {package}\n"
    "▪️ Hạn   : {duration}\n"
    "▪️ TT    : {price}\n"
    "⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢\n"
    "▶ {tool_url}\n"
    "☎ {support}")
TPL_SONG = (
    "~~~~ 🌊 PAW · TÍN HIỆU ĐÃ GỬI 🌊 ~~~~\n"
    "{name} ơi, key của đơn {order} đây nè:\n\n"
    "🔑 {key}\n\n"
    "🌊 Gói: {package}\n"
    "🌊 Thời hạn: {duration}\n"
    "🌊 Thanh toán: {price}\n\n"
    "~~~~ 🌊 ~~~~~ 🌊 ~~~~~ 🌊 ~~~~\n"
    "Kích hoạt tại: {tool_url}\n"
    "Hỗ trợ: {support}")
TPL_MEO = (
    " /(˶ᵔᵕᵔ˶)/ \n"
    "🐾 KEY CỦA {name} NÈ 🐾\n"
    "♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥\n"
    "🔑 {key}\n"
    "📦 {package} · ⏳ {duration}\n"
    "💰 {price} · 🧾 {order}\n"
    "♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥\n"
    "Vào {tool_url} dán key là xong nha 🐾\n"
    "Gặp gì khó cứ hú em: {support} 💬")
TPL_GALAXY = (
    "✦•┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈✦\n"
    "      🌌 GALAXY KEY 🌌\n"
    "✦•┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈✦\n"
    "Hi {name} 🌠 đơn {order} đã confirm!\n\n"
    "🔑 {key}\n\n"
    "━━━━━━━━━━━━━━\n"
    "💾 Gói : {package}\n"
    "⌛ Hạn : {duration}\n"
    "💳 TT  : {price}\n"
    "━━━━━━━━━━━━━━\n"
    "🚀 Kích hoạt: {tool_url}\n"
    "🛰 CSKH: {support}")
TPL_VUONG2 = (
    "╔═════════════════.*.🌙\n"
    "   PAW · BIÊN LAI CHÍNH THỨC\n"
    "🌙.*.═════════════════╗\n"
    "║ Mã đơn    : {order}\n"
    "║ Khách     : {name}\n"
    "║ Gói       : {package}\n"
    "║ Thời hạn  : {duration}\n"
    "║ Thanh toán: {price}\n"
    "╟───────────────────\n"
    "║ 🔑 {key}\n"
    "╚═════════════════.*.\n"
    "✅ ĐÃ XÁC NHẬN THANH TOÁN\n"
    "👉 {tool_url}\n"
    "☎ {support}")
TEMPLATES = {"dep": TPL_PRETTY, "hoadon": TPL_HOADON, "vip": TPL_VIP, "neon": TPL_NEON,
             "huongdan": TPL_HUONG_DAN, "camon": TPL_CAM_ON, "thanthien": TPL_THAN_THIEN,
             "baohanh": TPL_BAO_HANH, "royal": TPL_ROYAL, "sao": TPL_SA0,
             "kimcuong": TPL_DIAMOND, "nong": TPL_HOT, "tim": TPL_TIM, "cafe": TPL_CAFE,
             "matrix": TPL_MATRIX, "khoiluong": TPL_KHOI, "xanh": TPL_XANH,
             "vuong": TPL_VUONG, "song": TPL_SONG, "meo": TPL_MEO, "galaxy": TPL_GALAXY,
             "bienlai": TPL_VUONG2, "gon": TPL_SHORT, "dong": TPL_DONG,
             "trang": TPL_TRANG_TRONG, "toi_gian": TPL_MIN}
TEMPLATE_NAMES = {"dep": "✨ Đẹp (mặc định)", "hoadon": "🧾 Hoá đơn", "vip": "👑 VIP khung", "neon": "⚡ Neon",
                  "huongdan": "📋 Đầy đủ hướng dẫn", "camon": "💙 Cảm ơn", "thanthien": "🥰 Thân thiện",
                  "baohanh": "🛡 Bảo hành", "royal": "👑 Royal", "sao": "⭐ Sao",
                  "kimcuong": "💎 Kim cương", "nong": "🔥 Nóng", "tim": "💖 Thương yêu",
                  "cafe": "☕ Nhẹ nhàng", "matrix": "🟩 Ma trận", "khoiluong": "▅ Khối",
                  "xanh": "🌿 Tươi mát", "vuong": "⬜ Lục giác", "song": "🌊 Sóng",
                  "meo": "🐱 Dễ thương", "galaxy": "🌌 Galaxy", "bienlai": "🌙 Biên lai năm",
                  "gon": "📨 Gọn", "dong": "➖ 1 dòng",
                  "trang": "📄 Trang nhã", "toi_gian": "⚡ Tối giản"}
OLD_DEFAULT_TPL = "✅ THANH TOÁN THÀNH CÔNG\n──────────\n🔑 Key: {key}\n📦 Gói: {package}\n💰 Giá: {price}\n📅 Hạn dùng: {expiry}\n🎮 Dùng cho: Hũ + MD5\n──────────\nDán key vào ô KÍCH HOẠT trong tool để dùng 🍀"
DEFAULT_SETTINGS = {
    "payment_template": TPL_PRETTY,
    "default_prefix": "PAXU",
    "tool_url": "",
    "support": "https://t.me/K0ZT1",
}
STORE.setdefault("settings", {})
for k, v in DEFAULT_SETTINGS.items():
    STORE["settings"].setdefault(k, v)
# Nâng cấp mẫu cũ (có link kích hoạt) → mẫu gọn mới
if ("{activate_url}" in STORE["settings"].get("payment_template", "")
        or STORE["settings"].get("payment_template", "") == OLD_DEFAULT_TPL):
    STORE["settings"]["payment_template"] = DEFAULT_SETTINGS["payment_template"]

# Gói chuẩn: 1 / 3 / 7 / 30 ngày (+ vĩnh viễn). Store cũ giữ nguyên, chỉ bổ sung thiếu.
if not STORE["packages"]:
    for pid, p in {
        "P1":  {"name": "Gói 1 Ngày",  "icon": "🌞", "price": "30K",   "days": 1,  "max_devices": 1},
        "P3":  {"name": "Gói 3 Ngày",  "icon": "🌙", "price": "75K",   "days": 3,  "max_devices": 1},
        "P7":  {"name": "Gói 7 Ngày",  "icon": "📆", "price": "135K",  "days": 7,  "max_devices": 1},
        "P30": {"name": "Gói 30 Ngày", "icon": "🗓️", "price": "200K",  "days": 30, "max_devices": 1},
        "PLT": {"name": "Gói Vĩnh Viễn", "icon": "♾️", "price": "2.000K", "days": 0, "max_devices": 1},
    }.items():
        STORE["packages"][pid] = {"id": pid, **p}
else:
    for pid, dy in {"P1": 1, "P3": 3, "P7": 7, "P30": 30}.items():
        if pid not in STORE["packages"]:
            STORE["packages"][pid] = {"id": pid, "name": "Gói %d Ngày" % dy, "icon": "📆",
                                       "price": "", "days": dy, "max_devices": 1}
for _p in STORE["packages"].values(): _p.setdefault("hours", 0)
for _pid, _w in {"P1": "22K", "P3": "50K", "P7": "90K", "P30": "145K"}.items():
    if _pid in STORE["packages"]: STORE["packages"][_pid].setdefault("wholesale", _w)
save_store()

# ═══════════════════════════════════════════════════════════════════════════════
#  PHÂN TÍCH CẦU CHO ADMIN/API — đọc từ ENGINE TITAN v1 (không còn thuật toán riêng)
# ═══════════════════════════════════════════════════════════════════════════════
# ═══════════════════════════════════════════════════════════════════════════════
#  QUÉT LOẠI CẦU (v1) — nhiều loại cầu, mỗi loại được BACKTEST WALK-FORWARD trên lịch sử thật.
#  Mỗi mẫu cầu chỉ được "tin" khi khoảng tin cậy Wilson 98% nằm hẳn một phía của 50%.
#  Không có mẫu nào đạt lợi thế → nói thẳng "không có lợi thế", không bịa dự đoán.
# ═══════════════════════════════════════════════════════════════════════════════
_QC_MIN_N = 25          # tối thiểu số lần mẫu cầu từng xuất hiện mới được kết luận
_QC_Z = 2.33            # ~98% một phía (nhiều mẫu được thử nên khắt khe hơn 90%)
_QC_NAMES = {
    "BET3": "Bệt 3–4 phiên", "BET5": "Bệt dài ≥5", "ALT4": "1-1 (đảo) ≥4", "ALT6": "1-1 dài ≥6",
    "CK1": "Chu kỳ đều (2-2, 3-3…)", "CK2": "Chu kỳ 2 nhịp (1-2-1-2, 2-3-2-3…)", "CK3": "Chu kỳ 3 nhịp (1-2-3-1-2-3…)",
    "UP": "Bậc thang lên (1-2-3…)", "DN": "Bậc thang xuống (3-2-1…)",
    "NG": "Ngữ cảnh lặp (chuỗi này từng ra → thường ra gì)", "NGH10": "Nghiêng 10 phiên (≥70%)",
    "NGH20": "Nghiêng 20 phiên (≥65%)", "DIEM": "Điểm cực (tổng ≥15 hoặc ≤6)",
}

def _qc_expect(L, runs, p_exp):
    """Run hiện tại đang dài c; kỳ vọng dài p_exp → chưa đủ thì ĐI TIẾP, đủ rồi thì ĐỔI."""
    v, c = runs[-1]
    if p_exp < 1: return None
    return v if c < p_exp else 1 - v

def _qc_signals(runs, ps, i, sums):
    """Tín hiệu mọi mẫu cầu tại thời điểm có i phiên (chỉ dùng dữ liệu TRƯỚC phiên i). → {mã: (phía_bit, nhãn)}"""
    out = {}
    if not runs: return out
    v, c = runs[-1]; L = [r[1] for r in runs[:-1]]
    if 3 <= c <= 4: out["BET3"] = (v, "bệt %d %s" % (c, "TÀI" if v else "XỈU"))
    if c >= 5: out["BET5"] = (v, "bệt %d %s" % (c, "TÀI" if v else "XỈU"))
    if len(runs) >= 4 and c == 1 and all(r[1] == 1 for r in runs[-4:]):
        k = 0
        for r in reversed(runs):
            if r[1] == 1: k += 1
            else: break
        out["ALT4"] = (1 - v, "xen kẽ %d phiên liền" % k)
        if k >= 6: out["ALT6"] = (1 - v, "xen kẽ %d phiên liền" % k)
    for p, key in ((1, "CK1"), (2, "CK2"), (3, "CK3")):
        if len(L) >= 2 * p and L[-p:] == L[-2 * p:-p]:
            cyc = L[-p:]
            if p == 1 and cyc[0] < 2: continue
            if p > 1 and len(set(cyc)) == 1: continue
            s = _qc_expect(L, runs, L[-p])
            if s is not None:
                out[key] = (s, "cầu %s lặp 2 vòng · run hiện tại %d/%d" % ("-".join(map(str, cyc)), c, L[-p]))
    if len(L) >= 3:
        a, b_, d = L[-3:]
        if b_ == a + 1 and d == b_ + 1:
            s = _qc_expect(L, runs, d + 1)
            if s is not None: out["UP"] = (s, "bậc thang %d-%d-%d → kỳ vọng %d" % (a, b_, d, d + 1))
        elif b_ == a - 1 and d == b_ - 1 and d > 1:
            s = _qc_expect(L, runs, d - 1)
            if s is not None: out["DN"] = (s, "bậc thang %d-%d-%d → kỳ vọng %d" % (a, b_, d, d - 1))
    if i >= 10:
        t = ps[i] - ps[i - 10]
        if t >= 7: out["NGH10"] = (1, "%d/10 phiên gần nhất là TÀI" % t)
        elif t <= 3: out["NGH10"] = (0, "%d/10 phiên gần nhất là XỈU" % (10 - t))
    if i >= 20:
        t = ps[i] - ps[i - 20]
        if t >= 13: out["NGH20"] = (1, "%d/20 phiên gần nhất là TÀI" % t)
        elif t <= 7: out["NGH20"] = (0, "%d/20 phiên gần nhất là XỈU" % (20 - t))
    if sums is not None and 0 < i <= len(sums):
        sm = sums[i - 1]
        if sm >= 15: out["DIEM"] = (1, "tổng điểm vừa ra %d" % sm)
        elif sm <= 6: out["DIEM"] = (0, "tổng điểm vừa ra %d" % sm)
    return out

def scan_cau(seq, sums=None):
    """Quét ~13 loại cầu. Trả về từng mẫu: đang chạy không · ra gì · từng đúng bao nhiêu · có lợi thế thống kê không · lý do."""
    seq = list(seq); n = len(seq)
    if n < 8:
        return {"da_du_du_lieu": False, "so_phien": n, "ghi_chu": "cần ≥ 8 phiên để nhận diện cầu (đang có %d)" % n}
    b = [1 if s == "TAI" else 0 for s in seq]
    sm = list(sums) if (sums is not None and len(sums) == n) else None
    ps = [0]
    for x in b: ps.append(ps[-1] + x)
    stat = {k: [0, 0] for k in _QC_NAMES}
    ng_ctx = {L: {} for L in (3, 4, 5, 6, 7, 8)}        # v31: ngữ cảnh lặp dài hơn → nhận cầu tốt hơn
    runs = []

    def ng_sig(i):
        for L in (8, 7, 6, 5, 4, 3):
            if i < L: continue
            cnt = ng_ctx[L].get(tuple(b[i - L:i]))
            if cnt and cnt[0] + cnt[1] >= 4:
                m = max(cnt)
                if m / (cnt[0] + cnt[1]) >= 0.65:
                    return (1 if cnt[1] > cnt[0] else 0, "chuỗi %s từng ra %d lần → %d lần ra TÀI / %d lần ra XỈU" % (
                        "".join("T" if x else "X" for x in b[i - L:i]), cnt[0] + cnt[1], cnt[1], cnt[0]))
        return None

    now = {}
    for i in range(0, n + 1):
        sg = _qc_signals(runs, ps, i, sm); g = ng_sig(i)
        if g: sg["NG"] = g
        if i == n: now = sg; break
        if i >= 24:
            for k, (pr, _lb) in sg.items():
                stat[k][1] += 1; stat[k][0] += 1 if pr == b[i] else 0
        for L in (3, 4, 5, 6, 7, 8):
            if i >= L:
                key = tuple(b[i - L:i]); ng_ctx[L].setdefault(key, [0, 0])[b[i]] += 1
        if runs and runs[-1][0] == b[i]: runs[-1][1] += 1
        else: runs.append([b[i], 1])

    mau = []; votes_t = votes_x = 0.0; kt = kx = 0
    wy_t = wy_x = 0.0                                   # v28: phiếu YẾU — mẫu đang chạy nhưng chưa đủ mẫu/không vượt 50%
    for k, nm in _QC_NAMES.items():
        h, m = stat[k]; act = k in now
        lo, hi = _wilson(h, m, _QC_Z) if m else (0.0, 1.0)
        if m < _QC_MIN_N: kl, ct = "CHƯA ĐỦ MẪU", "mới thấy %d lần (cần ≥ %d) — chưa kết luận" % (m, _QC_MIN_N)
        elif lo > 0.5: kl, ct = "THEO", "đúng %d/%d (%.0f%%), cận dưới tin cậy %.0f%% > 50%% → có lợi thế THỐNG KÊ" % (h, m, h / m * 100, lo * 100)
        elif hi < 0.5: kl, ct = "BẺ", "chỉ đúng %d/%d (%.0f%%), cận trên %.0f%% < 50%% → đánh NGƯỢC mẫu" % (h, m, h / m * 100, hi * 100)
        else: kl, ct = "NGANG MAY RỦI", "đúng %d/%d (%.0f%%), khoảng tin cậy %.0f–%.0f%% còn chứa 50%% → chưa chứng minh được gì" % (h, m, h / m * 100, lo * 100, hi * 100)
        row = {"ma": k, "ten": nm, "dang_chay": act, "hit": h, "n": m, "ti_le": round(h / m, 3) if m else None,
               "can_duoi": round(lo, 3), "can_tren": round(hi, 3), "ket_luan": kl, "co_loi_the": kl in ("THEO", "BẺ"), "ly_do": ct}
        if act:
            pr, lb = now[k]; row["nhan"] = lb; row["phia_mau"] = "TAI" if pr else "XIU"
            fin = pr if kl != "BẺ" else 1 - pr
            row["phia"] = ("TAI" if fin else "XIU") if kl in ("THEO", "BẺ") else None
            if kl in ("THEO", "BẺ"):
                w = (lo - 0.5) if kl == "THEO" else (0.5 - hi)
                if fin: votes_t += w; kt += 1
                else: votes_x += w; kx += 1
            else:
                w_y = (row["ti_le"] or 0.5) - 0.5          # v28: mẫu chưa chứng minh → phiếu yếu theo tỉ lệ đúng thật của nó
                if w_y:
                    if fin: wy_t += w_y
                    else: wy_x += w_y
        mau.append(row)
    mau.sort(key=lambda r: (not r["dang_chay"], not r["co_loi_the"], -(r["n"] or 0)))
    dang = [r for r in mau if r["dang_chay"]]
    if votes_t == votes_x:
        th = {"phia": None, "co_loi_the": False, "tai": kt, "xiu": kx,
              "ly_do": ("%d mẫu cầu đang chạy nhưng KHÔNG mẫu nào có lợi thế thống kê — kèo do hội đồng TITAN v1 quyết" % len(dang)) if dang
                       else "hiện không mẫu cầu nào đang chạy — kèo do hội đồng TITAN v1 quyết"}
    else:
        side = "TAI" if votes_t > votes_x else "XIU"
        th = {"phia": side, "co_loi_the": True, "tai": kt, "xiu": kx,
              "ly_do": "%d mẫu cầu CÓ lợi thế thống kê nghiêng %s (TÀI %d · XỈU %d)" % (kt + kx, "TÀI" if side == "TAI" else "XỈU", kt, kx)}
    ut = ["CK3", "CK2", "CK1", "UP", "DN", "ALT6", "ALT4", "BET5", "BET3", "NG", "NGH10", "NGH20", "DIEM"]
    cur = next((r for k in ut for r in dang if r["ma"] == k), None)
    w20 = b[-20:]; alt20 = sum(1 for j in range(1, len(w20)) if w20[j] != w20[j - 1]) / max(1, len(w20) - 1)
    mr20 = max(_run_lengths(seq[-20:])) if seq else 0
    if cur:
        cht = {"ten": cur["ten"], "chi_tiet": cur["nhan"], "nhan_dien_them": [r["ten"] for r in dang if r is not cur]}
    else:
        cht = {"ten": "Cầu loạn / chưa thành hình", "nhan_dien_them": [],
               "chi_tiet": "xen kẽ %d%% · bệt dài nhất %d · TÀI %d/%d phiên gần nhất — chưa khớp mẫu cầu nào" % (round(alt20 * 100), mr20, sum(w20), len(w20))}
    # v28: phía YẾU = đa số mẫu đang chạy (kể cả chưa đủ mẫu), chấm theo tỉ lệ đúng thật — tránh kẹt một phía khi chưa có bằng chứng mạnh
    th["phia_yeu"] = ("TAI" if wy_t > wy_x else "XIU") if abs(wy_t - wy_x) > 0.02 else None
    th["phieu_yeu"] = {"tai": round(wy_t, 3), "xiu": round(wy_x, 3)}
    return {"da_du_du_lieu": True, "so_phien": n, "cau_hien_tai": cht, "mau": mau, "tong_hop": th, "dang_chay": len(dang),
            "ghi_chu": "Mỗi mẫu được backtest walk-forward (chỉ dùng dữ liệu trước phiên đó). Kết quả xúc xắc là ngẫu nhiên: KHÔNG có thuật toán nào đúng 100%; "
                       "hệ thống chỉ báo cầu nào có bằng chứng thống kê và nói rõ khi không có."}


# ═══════════════════════════════════════════════════════════════════════════════
#  TRẠNG THÁI CẦU (v2) — cầu hiện tại là loại gì · đã chạy bao lâu · còn bền không ·
#  lịch sử cho thấy cầu kiểu này thường chạy thêm bao nhiêu phiên · gãy rồi hay chuyển sang cầu gì.
#  Mọi con số đo từ CHÍNH lịch sử của bàn; không đủ mẫu → nói "chưa đủ dữ liệu", KHÔNG bịa phía.
# ═══════════════════════════════════════════════════════════════════════════════
_CS_NAMES = {"BET": "Bệt", "ALT": "1-1 (đảo)", "LOAN": "Chưa thành cầu"}

def _cs_name(f):
    if f in _CS_NAMES: return _CS_NAMES[f]
    if f.startswith("CK"): p = f[2:]; return "Cầu %s-%s" % (p, p)
    return f

def _cs_wilson(k, n, z=1.96):
    if n <= 0: return (0.0, 1.0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return (max(0.0, c - h), min(1.0, c + h))

def _cs_family(runs):
    """(họ cầu, pha, phía_nếu_cầu_đi_tiếp) hoặc None. runs = [[giá_trị, độ_dài], …]"""
    v, c = runs[-1]
    k = 0
    for r in reversed(runs):
        if r[1] == 1: k += 1
        else: break
    if k >= 4 and c == 1: return ("ALT", min(k, 12), 1 - v)
    comp = [r[1] for r in runs[:-1]]
    if len(comp) >= 2 and comp[-1] == comp[-2] and 2 <= comp[-1] <= 6:
        p = comp[-1]; m = 0
        for x in reversed(comp):
            if x == p: m += 1
            else: break
        if c <= p: return ("CK%d" % p, (min(m, 4), c), v if c < p else 1 - v)
    if c >= 3: return ("BET", min(c, 10), v)
    return None

def cau_state(seq, max_n=500):
    seq = list(seq)[-max_n:]; n = len(seq)
    if n < 30:
        return {"du_lieu": False, "so_phien": n, "ghi_chu": "cần ≥ 30 phiên để đo độ bền cầu (đang có %d)" % n}
    b = [1 if s == "TAI" else 0 for s in seq]
    runs = []; states = []
    for x in b:
        if runs and runs[-1][0] == x: runs[-1][1] += 1
        else: runs.append([x, 1])
        states.append(_cs_family(runs))
    cur = states[-1]
    t20 = sum(b[-20:]); t50 = sum(b[-50:]); w50 = b[-50:]
    z50 = (t50 - len(w50) / 2) / ((len(w50) / 4) ** 0.5) if w50 else 0
    base = {"du_lieu": True, "so_phien": n, "tai_20": t20, "tai_50": t50, "lech_z50": round(z50, 2),
            "ghi_chu": "Đo thống kê trên lịch sử; kết quả game là ngẫu nhiên nên đây là xác suất, không phải cam kết."}
    if cur is None:
        base.update({"ho": "LOAN", "ten": _cs_name("LOAN"), "trang_thai": "CHƯA THÀNH CẦU", "phia": None,
                     "ly_do": "chuỗi gần nhất chưa khớp bệt / 1-1 / cầu chu kỳ → chờ cầu hình thành, không đoán bừa một phía"})
        return base
    F, ph, side = cur
    # tuổi hiện tại = số phiên liên tục đang ở họ F
    age = 0
    for s in reversed(states):
        if s and s[0] == F: age += 1
        else: break
    nn = kk = 0
    for j in range(n - 1):
        s = states[j]
        if s and s[0] == F and s[1] == ph:
            nn += 1; kk += 1 if b[j + 1] == s[2] else 0
    lo, hi = _cs_wilson(kk, nn); rate = kk / nn if nn else None
    # các đợt cầu họ F đã kết thúc trong lịch sử
    eps = []; j = 0
    while j < n:
        if states[j] and states[j][0] == F:
            s0 = j
            while j + 1 < n and states[j + 1] and states[j + 1][0] == F: j += 1
            if j < n - 1: eps.append((s0, j))
            j += 1
        else: j += 1
    lens = sorted(e - s + 1 for s, e in eps)
    rem = sorted(l - age for l in lens if l >= age)
    con_lai = None
    if len(rem) >= 8:
        q = lambda p: rem[min(len(rem) - 1, int(p * (len(rem) - 1) + 0.5))]
        con_lai = {"trung_vi": q(0.5), "p25": q(0.25), "p75": q(0.75), "n": len(rem)}
    nxt = {}
    for s, e in eps:
        st = states[e + 1] if e + 1 < n else None
        nm = st[0] if st else "LOAN"
        nxt[nm] = nxt.get(nm, 0) + 1
    ke = sorted(((_cs_name(k), round(v / len(eps), 3), v) for k, v in nxt.items()), key=lambda x: -x[1])[:3] if len(eps) >= 8 else []
    if nn < 12:
        tt, phia, why = "CHƯA ĐỦ DỮ LIỆU", None, "cầu %s ở pha này mới gặp %d lần trong lịch sử — chưa đủ kết luận" % (_cs_name(F), nn)
    elif lo > 0.5:
        tt, phia = "ỔN · CẦU CÒN KHỎE", ("TAI" if side else "XIU")
        why = "pha này từng đi tiếp %d/%d lần (%d%%, cận dưới %d%% > 50%%)" % (kk, nn, round(rate * 100), round(lo * 100))
    elif hi < 0.5:
        tt, phia = "SẮP GÃY · NÊN ĐỔI", ("XIU" if side else "TAI")
        why = "pha này chỉ đi tiếp %d/%d lần (%d%%, cận trên %d%% < 50%%) → lịch sử thường đổi nhịp" % (kk, nn, round(rate * 100), round(hi * 100))
    else:
        tt, phia = "TRUNG LẬP · CHƯA RÕ", None
        why = "đi tiếp %d/%d lần (%d%%) — khoảng tin cậy còn chứa 50%%, không có lợi thế → chờ" % (kk, nn, round(rate * 100))
    base.update({"ho": F, "ten": _cs_name(F), "tuoi": age, "trang_thai": tt, "phia": phia, "p_tiep": None if rate is None else round(rate, 3),
                 "khoang_tin_cay": [round(lo, 3), round(hi, 3)], "n_mau": nn, "con_lai": con_lai, "so_dot_da_ket_thuc": len(eps),
                 "cau_ke_tiep": [{"ten": a, "ty_le": b_, "so_lan": c_} for a, b_, c_ in ke], "ly_do": why})
    return base


def scan_cau_safe(seq, sums=None):
    try:
        r = scan_cau(seq, sums)
        if isinstance(r, dict):
            try: r["trang_thai_cau"] = cau_state(seq)
            except Exception as e2: r["trang_thai_cau"] = {"du_lieu": False, "ghi_chu": "đo độ bền cầu tạm lỗi (%s)" % type(e2).__name__}
        return r
    except Exception as e: return {"da_du_du_lieu": False, "so_phien": len(seq), "ghi_chu": "quét cầu tạm lỗi (%s) — engine chính vẫn chạy" % type(e).__name__}


# ══════════════════════════════════════════════════════════════════════════════
#  v28 BIAS HUNTER — kiểm định xúc xắc có THẬT SỰ ngẫu nhiên không
#  Đây là lợi thế DUY NHẤT có thật trong cờ bạc online: nếu RNG của nhà cái bị
#  lệch (bẩn), thống kê bắt được → đánh theo phía lệch. Nếu sạch → nói thẳng
#  RANDOM, không bịa lợi thế, không thổi tin cậy.
# ══════════════════════════════════════════════════════════════════════════════
_3D6_P = [1, 3, 6, 10, 15, 21, 25, 27, 27, 25, 21, 15, 10, 6, 3, 1]   # 216 tổ hợp, tổng 3→18

def _bias_hunter(seq, sums=None):
    """3 phép thử trên ≥150 phiên: z-test tỉ lệ TÀI (chuẩn 3d6 = 48.61%),
    runs-test nhịp T/X, χ² phân bố tổng điểm. Trả verdict + phía nếu lệch thật."""
    b = [1 if s == "TAI" else 0 for s in seq]
    n = len(b)
    out = {"n": n, "verdict": "CHƯA ĐỦ DỮ LIỆU", "side": None, "manh": 0.0, "ghi_chu": "", "z_tai": None, "z_run": None, "chi2": None, "ti_le_tai": None}
    if n < 150:
        out["ghi_chu"] = "cần ≥ 150 phiên để kiểm định nghiêm túc (đang có %d)" % n
        return out
    p0 = 0.4861
    pt = sum(b) / n
    se = (p0 * (1 - p0) / n) ** 0.5
    z_tai = (pt - p0) / se
    R = 1 + sum(1 for i in range(1, n) if b[i] != b[i - 1])
    n1 = sum(b); n0 = n - n1
    if n1 and n0:
        mu = 2.0 * n1 * n0 / n + 1.0
        sd = (((mu - 1.0) * (mu - 2.0)) / (n - 1)) ** 0.5 if n > 2 else 0.0
        z_run = (R - mu) / sd if sd > 0 else 0.0
    else:
        z_run = 0.0
    chi2 = None
    if sums and len(sums) == n:
        sv = [s for s in sums[-300:] if isinstance(s, int)]
        if len(sv) >= 150:
            obs = Counter(sv)
            exp = {i + 3: p / 216.0 * len(sv) for i, p in enumerate(_3D6_P)}
            chi2 = sum((obs.get(k, 0) - e) ** 2 / e for k, e in exp.items() if e >= 5)
    side = None; manh = 0.0; nd = []
    if abs(z_tai) >= 2.33:                                  # p < 1% hai phía
        side = "TAI" if z_tai > 0 else "XIU"
        manh = min(0.12, (abs(z_tai) - 2.33) * 0.02)
        nd.append("tỉ lệ TÀI %d/%d = %.1f%% lệch %.1fσ khỏi chuẩn 3d6 48.6%%" % (n1, n, pt * 100, abs(z_tai)))
    if abs(z_run) >= 1.96:
        nd.append("nhịp T/X KHÔNG ngẫu nhiên (runs z=%.2f — chuỗi xen kẽ/bệt lệch hẳn mô hình)" % z_run)
    if chi2 is not None and chi2 >= 25.0:
        nd.append("phân bố tổng điểm 3–18 lệch chuẩn (χ²=%.1f, df=15)" % chi2)
    lech_that = side is not None or abs(z_run) >= 1.96 or (chi2 is not None and chi2 >= 25.0)
    if side:
        out["verdict"] = "LỆCH THẬT" if abs(z_tai) >= 2.33 else "NGHI BẬN"
    elif lech_that:
        out["verdict"] = "NGHI BẬN (chưa rõ phía)"
    else:
        out["verdict"] = "RANDOM"
    out["side"] = side; out["manh"] = manh
    out["ghi_chu"] = "; ".join(nd) if nd else "xúc xắc qua được cả 3 phép thử — không có lợi thế thật để thổi số"
    out["z_tai"] = round(z_tai, 2); out["z_run"] = round(z_run, 2)
    out["chi2"] = round(chi2, 1) if chi2 is not None else None
    out["ti_le_tai"] = round(pt, 4)
    return out

def analyze_cau(seq):
    seq = list(seq)
    if len(seq) < 5: return {"da_du_du_lieu": False, "khung_da_phien": []}
    b = [1 if s == "TAI" else 0 for s in seq]; win = _eng_windows(b)
    rl = _run_lengths(seq); last, rlen = seq[-1], rl[-1]
    rows = []
    for w in win:
        n = w["tai"] + w["xiu"]; ph = w["phia"]
        rows.append({"khung": w["w"], "tai": w["tai"], "xiu": w["xiu"], "lech": round((w["tai"] - w["xiu"]) / max(1, n), 3),
                     "p_tai": round(0.5 + (0.08 if ph == "TAI" else -0.08 if ph == "XIU" else 0.0), 3),
                     "goc": "đảo" if w["loai"] in ("1-1", "NHỊP 2") else "theo", "loai": w["loai"]})
    zone = lambda w: {"so_phien": min(w, len(seq)), "tai": seq[-w:].count("TAI"), "xiu": seq[-w:].count("XIU")}
    nt = sum(1 for r in rows if r["p_tai"] >= 0.53); nx = sum(1 for r in rows if r["p_tai"] <= 0.47)
    mr = max(rl[-30:])
    return {"da_du_du_lieu": True, "dang_cau": "-".join(str(x) for x in rl[-5:]),
            "phan_loai": win[1]["loai"] if len(win) > 1 else "—", "run_hien_tai": {"ben": last, "do_dai": rlen},
            "ngan": zone(4), "trung": zone(13), "dai": zone(24), "khung_da_phien": rows,
            "dong_thuan_da_khung": {"tai": nt, "xiu": nx, "trung_tinh": len(rows) - nt - nx, "tong_khung": len(rows),
                                    "mo_ta": "chu kỳ 4/13/24: " + " · ".join("%dp %s%s" % (r["khung"], r["loai"], "" if r["p_tai"] == .5 else (" → TÀI" if r["p_tai"] > .5 else " → XỈU")) for r in rows)},
            "p_tai_da_khung": round(sum(r["p_tai"] for r in rows) / max(1, len(rows)), 3),
            "p_gay_run": None, "nguon_p": "TITAN v1", "khuyen_nghi": "THEO engine" if mr else "CHỜ_NHỊP", "quet_cau": scan_cau_safe(seq)}

def analyze_chu_ky(seq, sums=None, pk=None):
    seq = list(seq); n = len(seq)
    if n < 12: return {"da_du_du_lieu": False, "ghi_chu": "cần ≥ 12 phiên (có %d)" % n}
    pk = pk if isinstance(pk, dict) else {}
    rl = _run_lengths(seq); cv = (pk.get("cau_v32") or {}).get("cau") or {}
    ev = pk.get("evaluation") or {}; ne = int(ev.get("n") or 0); acc = ev.get("accuracy_30")
    side = pk.get("side"); conf = int(pk.get("confidence") or 50)
    seg = [seq[i:i + 10] for i in range(max(0, n - 60), n, 10)]
    return {"da_du_du_lieu": True, "so_phien": n, "run_hien_tai": rl[-1], "cau_run": "-".join(str(x) for x in rl[-8:]),
            "du_doan": side, "do_tin_cay": round(conf / 100.0, 3), "nhip": cv.get("ten") or "—",
            "do_thuan": cv.get("diem") or 0.0, "muc": cv.get("trang_thai") or "CẦU LOẠN",
            "trang_thai": "TÁC ĐỘNG" if side else "CHỜ", "ket_luan": pk.get("reasoning") or "chưa có dự đoán",
            "tin_hieu": [{"nguon": g["ten"], "huong": g["phia"] if side else "TỪ CHỐI", "trong_so": g["trong_so"]} for g in (pk.get("goc_nhin") or [])[:6]],
            "backtest": {"so_phien_thu": ne, "so_lan_ra_tin_hieu": ne, "dung": int(round((acc or 0) * ne)), "ty_le": (round(acc * 100) if acc is not None else None)},
            "song_ty_le_tai": [round(s.count("TAI") / len(s), 2) for s in seg if s],
            "luu_y": "Engine TITAN v1: 6 chuyên gia đọc dữ liệu thật, trọng số học online (Hedge) sau mỗi phiên; luôn phân tích và ra kèo mọi phiên."}

def stability_info(brain):
    hits = list(getattr(brain, "hit", [])); n = len(hits)
    acc = round(sum(hits) / n, 3) if n else None; ls = getattr(brain, "loss_streak", 0)
    che_do = "BÌNH_THƯỜNG" if ls < 3 else "GIẢM_TIN_CÂY" if ls < 5 else "TẨN_TRỌNG_TỐI_ĐA"
    return {"danh_gia_phien": n, "do_chinh_xac_30": acc, "chuoi_thua": ls, "che_do": che_do,
            "chu_thich": ("Đang ở chế độ an toàn: hệ thống siết độ tin cậy, ưu tiên không bắt nhịp bừa" if ls >= 3 else "Hệ thống hoạt động ổn định")}

# ═══════════════════════════════════════════════════════════════════════════════
#  /MAKEY — KÍCH HOẠT KEY
# ═══════════════════════════════════════════════════════════════════════════════
_makey_fails, _makey_block = {}, {}

def _ratelimit(ip):
    now = time.time()
    if _makey_block.get(ip, 0) > now: return False
    _makey_fails[ip] = [t for t in _makey_fails.get(ip, []) if now - t < 300]
    return len(_makey_fails[ip]) < 10

def _record_fail(ip):
    _makey_fails.setdefault(ip, []).append(time.time())
    if len(_makey_fails[ip]) >= 10: _makey_block[ip] = time.time() + 600

@app.route("/makey", methods=["GET", "POST"])
def makey():
    """Kích hoạt key: POST {"key": ...} hoặc GET /makey?key=...&device=tên
    → trả token + quyền các bàn theo GAME của key (LC79 hoặc Sunwin)."""
    ip = (request.headers.get("X-Forwarded-For", "").split(",")[0].strip() or request.remote_addr or "0.0.0.0")
    if not _ratelimit(ip):
        return out({"ok": False, "loi": "rate_limited", "thong_bao": "Thử quá nhiều lần, chờ 10 phút"}, 429)
    j = request.get_json(silent=True) or {}
    key = (j.get("key") or request.form.get("key") or request.args.get("key") or "").strip().upper()
    dev_name = (j.get("device") or request.args.get("device") or "").strip()[:40]
    dev_id = (j.get("device_id") or request.headers.get("X-Device-ID") or "").strip()[:80]
    if not key:
        return out({"ok": False, "loi": "missing_key", "thong_bao": "Thiếu key — gửi {\"key\": \"PAXU-XXXX-XXXX-XXXX\"}"}, 400)
    k = get_key_by_key(key)
    if k is None:
        _record_fail(ip)
        return out({"ok": False, "loi": "invalid_key", "thong_bao": "Key không tồn tại"}, 404)
    # LUU Y: key_is_usable() coi "chua kich hoat" la KHONG usable, nhung
    # /makey chinh la noi KICH HOAT lan dau - khong duoc chan truong hop
    # nay, chi chan khoa / het han (loi code goc gay vong lap, khong ai
    # kich hoat duoc key moi).
    st = key_status(k)
    if k.get("role") != "admin" and st in ("khóa", "hết hạn"):
        _msg = "key đã bị khóa" if st == "khóa" else "key đã hết hạn — liên hệ admin gia hạn"
        return out({"ok": False, "loi": "key_locked", "thong_bao": _msg}, 403)
    first = False
    if not k.get("token"):
        k["token"] = secrets.token_urlsafe(24)
        first = True
    if k.get("role") != "admin":
        if not k.get("activated"):
            _sec = _key_dur_sec(k)
            if _sec:  # tính hạn từ lúc kích hoạt (hỗ trợ cả giờ)
                k["expires_ts"] = time.time() + _sec
                k["expires_at"] = datetime.fromtimestamp(k["expires_ts"], VN).replace(microsecond=0).isoformat()
            k["activated"] = True; k["activated_at"] = now_iso(); first = True
        # bind thiết bị (tối đa max_devices token riêng, đơn giản: 1 token)
        if first or not k.get("devices"):
            k.setdefault("devices", {})[k["token"]] = {
                "activated_at": now_iso(), "last_call": None, "ip": ip,
                "ua": (request.headers.get("User-Agent", "") or "")[:120],
                "calls_hu": 0, "calls_md5": 0, "calls_sunwin": 0}
            if dev_name: k["devices"][k["token"]]["name"] = dev_name
            if dev_id: k["devices"][k["token"]]["device_id"] = dev_id
    save_store()
    pk = STORE["packages"].get(k.get("package_id") or "", {})
    msg_tt = _payment_msg(k)
    # v12: mỗi GAME một loại key riêng — token chỉ mở các bàn của game key đó
    _codes = key_allowed_codes(k)
    return out({"ok": True,
                "tieude": "✅ KÍCH HOẠT THÀNH CÔNG!",
                "token": k["token"], "key": k["key"], "ten": k.get("name", ""),
                "goi": k.get("package_name") or pk.get("name", ""), "het_han": k.get("expires_at") or "Vĩnh viễn ♾️",
                "thoi_han": _dur_text(_key_dur_sec(k)), "con_lai_giay": (max(0, int(k["expires_ts"] - time.time())) if k.get("expires_ts") else None),
                "game": k.get("game") or "all",
                "quyen": _codes,
                "api_du_doan": {c: f"{BASE_URL}/api/{k['token']}/{c}" for c in _codes},
                "api_lich_su": {c: f"{BASE_URL}/api/{k['token']}/history/{c}" for c in _codes},
                "tin_nhan_thanh_toan": msg_tt,
                "lan_dau_kich_hoat": first})

# ═══════════════════════════════════════════════════════════════════════════════
#  API DỰ ĐOÁN (CẦN KEY ĐÃ KÍCH HOẠT)
# ═══════════════════════════════════════════════════════════════════════════════
@app.route("/api/<token>/<code>", methods=["GET", "OPTIONS"])
def api_predict(token, code):
    code = code.lower()
    if code not in URLS:
        return out({"ok": False, "loi": "not_found", "thong_bao": "Bàn không hợp lệ: " + ", ".join(URLS)}, 404)
    k = get_key_by_token(token)
    ok, msg = key_is_usable(k)
    if not ok:
        return out({"ok": False, "loi": "unauthorized", "thong_bao": msg, "huong_dan": "POST /makey {\"key\": ...}"}, 401)
    if not key_access_ok(k, code):
        return out({"ok": False, "loi": "wrong_game", "thong_bao": f"Key này loại {GAMES.get(k.get('game') or 'all', 'all')} — không mở được bàn {NAMES[code]}. Mua key riêng cho game đó nhé."}, 403)
    dev_ok, dev_msg = device_check(k, token, req_device_id())
    if not dev_ok:
        return out({"ok": False, "loi": "device_mismatch", "thong_bao": dev_msg}, 403)
    t, err = table_or_error(code)
    if err: return err
    touch_call(k, token, code); save_store()
    res = view_main(t)
    seq = list(t.brain.engine.seq)
    res["phan_tich_cau"] = analyze_cau(seq)
    res["on_dinh"] = stability_info(t.brain)
    pk = STORE["packages"].get(k.get("package_id") or "", {})
    con_lai = "Vĩnh viễn ♾️"
    if k.get("expires_ts"):
        giay = max(0, int(k["expires_ts"] - time.time()))
        con_lai = f"{giay // 86400} ngày {giay % 86400 // 3600} giờ"
    res["key"] = {"key": k["key"], "ten": k.get("name", ""), "goi": pk.get("name", ""),
                  "game": k.get("game") or "all", "ten_game": GAMES.get(k.get("game") or "all", "Tất cả"),
                  "con_lai": con_lai, "dieu_khoan": "1 key 1 game — " + GAMES.get(k.get("game") or "all", "Tất cả")}
    return out(res)

@app.route("/api/<token>/history/<code>")
def api_history(token, code):
    code = code.lower()
    if code not in URLS:
        return out({"ok": False, "loi": "not_found", "thong_bao": "Bàn không hợp lệ: " + ", ".join(URLS)}, 404)
    k = get_key_by_token(token)
    ok, msg = key_is_usable(k)
    if not ok:
        return out({"ok": False, "loi": "unauthorized", "thong_bao": msg}, 401)
    if not key_access_ok(k, code):
        return out({"ok": False, "loi": "wrong_game", "thong_bao": f"Key này không mở được bàn {NAMES[code]}"}, 403)
    dev_ok, dev_msg = device_check(k, token, req_device_id())
    if not dev_ok:
        return out({"ok": False, "loi": "device_mismatch", "thong_bao": dev_msg}, 403)
    t, err = table_or_error(code)
    if err: return err
    touch_call(k, token, code); save_store()
    try: limit = max(1, min(HIST_MAX, int(request.args.get("limit", HIST_MAX))))
    except Exception: limit = HIST_MAX
    return out(view_history(t, limit))

@app.get("/huong-dan")
def huong_dan():
    """Trang JSON hướng dẫn cho ai làm tool HTML gọi API."""
    return out({
        "ok": True,
        "tieu_de": "📖 HƯỚNG DẪN GỌI API PAW TX (cho tool HTML riêng)",
        "buoc_1_kich_hoat_key": {
            "mo_ta": "Tool gọi endpoint này khi khách dán key vào ô KÍCH HOẠT (cần key admin đã tạo).",
            "phuong_thuc": "POST",
            "url": BASE_URL + "/makey",
            "body_json": {"key": "PAXU-XXXX-XXXX-XXXX"},
            "hoac_get": BASE_URL + "/makey?key=PAXU-XXXX-XXXX-XXXX",
            "tra_ve_quan_trong": "token — lưu lại, mọi API sau dùng token này (một lần kích hoạt là đủ)",
            "loi_thuong_gap": {"invalid_key": "key không tồn tại", "key_locked": "key bị khóa/hết hạn/chưa kích hoạt được"}
        },
        "buoc_2_goi_du_doan_3_ban": {
            **{"phuong_thuc": "GET",
               "tra_ve": {"du_doan_tiep_theo": "phien_hien_tai.du_doan (TAI/XIU/null=CHỜ)", "do_tin_cay": "phien_hien_tai.do_tin_cay",
                          "ly_do": "tu_hoc + phan_tich_cau + ly_do chi tiết trong phien_hien_tai", "cau": "phien_hien_tai.cau (VD 1-2-1)"},
               "vi_du_js": "const r = await fetch('" + BASE_URL + "/api/' + token + '/hu').then(x=>x.json());\nalert(r.phien_hien_tai.du_doan);"},
            **{c: BASE_URL + "/api/<TOKEN>/" + c for c in URLS},
            **{"_luu_y_phan_quyen": "mỗi GAME một loại key riêng: key LC79 mở Hũ + MD5, key Sunwin mở Sunwin riêng"}},
        "buoc_3_lich_su": {**{c: BASE_URL + "/api/<TOKEN>/history/" + c + "?limit=50" for c in URLS}},
        "luu_y": ["mỗi game một key riêng: key LC79 (Hũ + MD5) và key Sunwin (bàn Sunwin) không thay thế nhau",
                   "Token sống theo key, hết hạn khi key hết hạn/bị khóa",
                   "API trả JSON in đẹp, thêm ?compact=1 để gọn"]})

@app.get("/ping")
def ping(): return out({"ok": True, "t": now_iso()})

@app.get("/")
def index():
    return out({"ok": True, "api": "PAW TX v14 STUDIO — 3 bàn (LC79 Hũ/MD5 + Sunwin) · key theo game · Governor ổn định (cấm mặc định) · nhịp run 1 đáp án · Gói + Đơn + CTV + Engine84 + 26 mẫu tin",
                "su_dung": ["1) Admin tạo gói & key (SLL theo đơn hàng) — chọn GAME cho key",
                             "2) Admin thêm CTV tại /admin → tab CTV (cấp quyền, hạn mức, gói)",
                             "3) CTV đăng nhập /ctv → tạo key (bắt buộc tên khách) → gửi tin nhắn cho khách",
                             "4) Khách POST /makey {\"key\": ...} → nhận token + đúng các bàn của game key đó",
                             "5) GET /api/<token>/hu · GET /api/<token>/md5 · GET /api/<token>/sunwin"],
                "admin": "/admin"})

# ═══════════════════════════════════════════════════════════════════════════════
#  POLLER NỀN
# ═══════════════════════════════════════════════════════════════════════════════
def load_toggles():
    off = {x.strip() for x in os.getenv("DISABLED_TABLES", "").split(",") if x.strip()}
    try: saved = json.load(open(STATE_FILE))
    except Exception: saved = {}
    for c, t in TABLES.items(): t.enabled = bool(saved.get(c, c not in off))

def save_toggles():
    try: json.dump({c: t.enabled for c, t in TABLES.items()}, open(STATE_FILE, "w"))
    except Exception: pass

load_toggles()
_poller = {"on": False}; _plock = threading.Lock()

def _loop():
    while True:
        for t in TABLES.values():
            if t.enabled:
                try: t.refresh()
                except Exception: pass
        time.sleep(POLL_SEC)

@app.before_request
def start_poller():
    if not _poller["on"]:
        with _plock:
            if not _poller["on"]:
                _poller["on"] = True
                threading.Thread(target=_loop, daemon=True).start()
                threading.Thread(target=_backup_loop, daemon=True).start()
                threading.Thread(target=_ctv_enforce_loop, daemon=True).start()

def table_or_error(code):
    t = TABLES.get(code)
    if not t: return None, out({"ok": False, "loi": "not_found", "thong_bao": "Dùng hu, md5 hoặc sunwin"}, 404)
    if not t.enabled: return None, out({"ok": False, "loi": "table_off", "thong_bao": "Bàn %s đang tắt" % t.name}, 503)
    if not t.ready: t.refresh()
    elif time.time() - t.fetch_ts > STALE_SEC:
        threading.Thread(target=t.refresh, kwargs={"block": False}, daemon=True).start()
    if not t.ready:
        return None, out({"ok": False, "loi": "upstream_error", "thong_bao": "Chưa lấy được dữ liệu", "chi_tiet": t.err}, 503)
    return t, None

# ═══════════════════════════════════════════════════════════════════════════════
#  ADMIN API
# ═══════════════════════════════════════════════════════════════════════════════
# ───────── BẢO MẬT ADMIN v17 ─────────
# CSRF · cookie Strict/Secure · phiên trượt 30' + tuyệt đối 10h · gắn UA · thu hồi mọi phiên (epoch)
# TOTP 2FA (ADMIN_TOTP_SECRET) · IP allowlist (ADMIN_IPS) · chống dò mật khẩu backoff luỹ thừa · nhật ký kiểm toán
_adm_fails, _adm_block, _adm_strikes = {}, {}, {}
_totp_used = {"c": 0}
ADMIN_TOTP_SECRET = os.getenv("ADMIN_TOTP_SECRET", "").strip().replace(" ", "")
ADMIN_IPS = [x.strip() for x in os.getenv("ADMIN_IPS", "").split(",") if x.strip()]
_ADM_IDLE, _ADM_MAX = 1800, 10 * 3600

def _client_ip():
    """Chỉ tin X-Forwarded-For khi chạy sau proxy (Render): lấy hop CUỐI do proxy thêm, không lấy hop đầu (giả được)."""
    xff = request.headers.get("X-Forwarded-For", "")
    if xff and (os.getenv("RENDER") or os.getenv("TRUST_PROXY") == "1"):
        parts = [p.strip() for p in xff.split(",") if p.strip()]
        if parts: return parts[-1]
    return request.remote_addr or "0.0.0.0"

def _ua_hash():
    return hashlib.sha256((request.headers.get("User-Agent", "") or "").encode()).hexdigest()[:16]

def _audit(ev, note="", save=False):
    try:
        lst = STORE.setdefault("audit", [])
        lst.append({"t": now_iso(), "ev": ev, "ip": _client_ip(), "note": str(note)[:160],
                    "ua": (request.headers.get("User-Agent", "") or "")[:90]})
        if len(lst) > 400: del lst[:len(lst) - 400]
        if save: save_store()
    except Exception: pass

def _adm_blocked(ip):
    return _adm_block.get(ip, 0) > time.time()

def _adm_fail(ip):
    now = time.time()
    lst = [t for t in _adm_fails.get(ip, []) if now - t < 900]
    lst.append(now); _adm_fails[ip] = lst
    if len(lst) >= 5:                                   # 5 lần sai → khoá, mỗi lần tái phạm gấp đôi (tối đa 6h)
        k = _adm_strikes.get(ip, 0); _adm_strikes[ip] = k + 1
        _adm_block[ip] = now + min(21600, 900 * (2 ** k)); _adm_fails[ip] = []
        _audit("khoa_ip", "đăng nhập sai nhiều lần", True)

def _adm_ok(ip):
    _adm_fails.pop(ip, None); _adm_block.pop(ip, None); _adm_strikes.pop(ip, None)

def _totp_code(secret, counter):
    pad = "=" * (-len(secret) % 8)
    key = base64.b32decode(secret.upper() + pad, casefold=True)
    h = hmac.new(key, struct.pack(">Q", counter), hashlib.sha1).digest()
    o = h[-1] & 0x0F
    return "%06d" % ((struct.unpack(">I", h[o:o + 4])[0] & 0x7FFFFFFF) % 1000000)

def _totp_ok(code):
    if not ADMIN_TOTP_SECRET: return True
    code = "".join(ch for ch in str(code or "") if ch.isdigit())
    if len(code) != 6: return False
    c0 = int(time.time() // 30)
    for d in (0, -1, 1):
        c = c0 + d
        if c > _totp_used["c"] and hmac.compare_digest(_totp_code(ADMIN_TOTP_SECRET, c), code):
            _totp_used["c"] = c                          # mã dùng 1 lần, chống replay
            return True
    return False

def _adm_epoch(): return int(STORE.setdefault("adm_epoch", 1))

def authed():
    if not session.get("adm"): return False
    now = time.time()
    if session.get("adm_until", 0) <= now: return False
    if now - session.get("adm_last", 0) > _ADM_IDLE: return False
    if session.get("ep") != _adm_epoch(): return False
    if session.get("ua") != _ua_hash(): return False
    return True

def guard():
    if not authed(): return out({"ok": False, "loi": "unauthorized", "thong_bao": "Chưa đăng nhập"}, 401)
    return None

def _csrf_ok():
    tok = session.get("csrf") or ""
    got = request.headers.get("X-CSRF-Token", "")
    return bool(tok) and hmac.compare_digest(tok.encode(), got.encode())

@app.before_request
def admin_shield():
    """Cổng chung cho /admin*: allowlist IP, kiểm Origin, CSRF cho mọi thao tác ghi, phiên trượt."""
    p = request.path
    if not p.startswith("/admin"): return None
    if request.method == "OPTIONS": return make_response("", 204)
    if ADMIN_IPS and _client_ip() not in ADMIN_IPS:
        return make_response("Not found", 404)
    if request.method not in ("GET", "HEAD"):
        org = request.headers.get("Origin", "")
        if org and org.split("://", 1)[-1] != request.host:
            _audit("csrf_origin", org, True)
            return out({"ok": False, "loi": "forbidden", "thong_bao": "Nguồn yêu cầu không hợp lệ"}, 403)
        if p != "/admin/login" and authed() and not _csrf_ok():
            _audit("csrf_token", p, True)
            return out({"ok": False, "loi": "csrf", "thong_bao": "Phiên không hợp lệ (CSRF) — tải lại trang"}, 403)
    if authed():
        session["adm_last"] = time.time()
    return None

@app.after_request
def admin_headers(resp):
    if request.path.startswith("/admin"):
        for k in ("Access-Control-Allow-Origin", "Access-Control-Allow-Methods", "Access-Control-Allow-Headers",
                  "Access-Control-Expose-Headers", "Access-Control-Max-Age", "Access-Control-Allow-Private-Network"):
            resp.headers.pop(k, None)
        resp.headers["Cache-Control"] = "no-store, max-age=0"
        resp.headers["X-Frame-Options"] = "DENY"
        resp.headers["X-Content-Type-Options"] = "nosniff"
        resp.headers["X-Robots-Tag"] = "noindex, nofollow"
        resp.headers["Cross-Origin-Opener-Policy"] = "same-origin"
        resp.headers["Cross-Origin-Resource-Policy"] = "same-origin"
        resp.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=(), payment=()"
        resp.headers["Content-Security-Policy"] = (
            "default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
            "font-src 'self' https://fonts.gstatic.com data:; img-src 'self' data: https:; connect-src 'self'; "
            "frame-ancestors 'none'; base-uri 'none'; form-action 'self'")
        if os.getenv("RENDER") or os.getenv("COOKIE_SECURE") == "1":
            resp.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return resp

@app.get("/admin/api/authinfo")
def adm_authinfo():
    """Trang đăng nhập hỏi: đã cấu hình mật khẩu / 2FA chưa; nếu đã đăng nhập thì kèm CSRF token."""
    a = authed()
    return out({"ok": True, "has_password": bool(ADMIN_PASSWORD), "totp": bool(ADMIN_TOTP_SECRET),
                "authed": a, "csrf": (session.get("csrf") if a else None)})

@app.post("/admin/login")
def admin_login():
    ip = _client_ip()
    if _adm_blocked(ip):
        wait = int(_adm_block.get(ip, 0) - time.time())
        return out({"ok": False, "thong_bao": "Đã khoá tạm thời — thử lại sau %d phút" % (wait // 60 + 1)}, 429)
    if not ADMIN_PASSWORD:
        return out({"ok": False, "thong_bao": "Chưa đặt ADMIN_PASSWORD trên Render (Environment → thêm biến rồi redeploy)"}, 503)
    j = request.get_json(silent=True) or request.form
    pw = str(j.get("pw", "") or "")
    pw_ok = bool(pw) and hmac.compare_digest(pw.encode(), ADMIN_PASSWORD.encode())
    otp_ok = _totp_ok(j.get("otp", "")) if pw_ok else False
    if pw_ok and otp_ok:
        _adm_ok(ip)
        session.clear()                                  # xoay phiên: chống session fixation
        session.permanent = True
        now = time.time()
        session.update({"adm": True, "adm_until": now + _ADM_MAX, "adm_last": now, "ep": _adm_epoch(),
                        "ua": _ua_hash(), "csrf": secrets.token_urlsafe(32)})
        _audit("dang_nhap", "ok", True)
        return out({"ok": True, "thong_bao": "Đăng nhập thành công", "csrf": session["csrf"]})
    time.sleep(0.6)                                      # làm chậm dò mật khẩu
    _adm_fail(ip)
    _audit("dang_nhap_sai", "sai OTP" if pw_ok else "sai mật khẩu", True)
    return out({"ok": False, "thong_bao": ("Sai mã 2FA" if pw_ok else "Sai mật khẩu hoặc mã 2FA"),
                "can_otp": bool(ADMIN_TOTP_SECRET)}, 401)

@app.get("/admin/login")
def admin_login_get():
    """Đã bỏ đăng nhập bằng ?pw= (mật khẩu lọt vào log/lịch sử trình duyệt). Chỉ chuyển về trang admin."""
    return redirect("/admin")

@app.post("/admin/logout")
def admin_logout():
    if authed() and not _csrf_ok():
        return out({"ok": False, "loi": "csrf"}, 403)
    _audit("dang_xuat", "", True); session.clear()
    return out({"ok": True})

@app.get("/admin/api/security")
def adm_security():
    g = guard()
    if g: return g
    pwl = len(ADMIN_PASSWORD)
    checks = [
        {"ten": "Mật khẩu quản trị", "ok": pwl >= 12, "ghi_chu": "%d ký tự — nên ≥ 12, có chữ hoa/thường/số" % pwl},
        {"ten": "Xác thực 2 lớp (TOTP)", "ok": bool(ADMIN_TOTP_SECRET), "ghi_chu": "Đặt biến ADMIN_TOTP_SECRET (base32) để bật" if not ADMIN_TOTP_SECRET else "Đang bật"},
        {"ten": "Giới hạn IP (ADMIN_IPS)", "ok": bool(ADMIN_IPS), "ghi_chu": "Chưa giới hạn — tuỳ chọn" if not ADMIN_IPS else "%d IP được phép" % len(ADMIN_IPS)},
        {"ten": "Cookie Secure + HTTPS", "ok": bool(app.config.get("SESSION_COOKIE_SECURE")), "ghi_chu": "Bật khi chạy trên Render/HTTPS"},
        {"ten": "SECRET_KEY cố định", "ok": bool(os.getenv("SECRET_KEY")), "ghi_chu": "Không đặt → mỗi lần redeploy mọi phiên bị đăng xuất"},
        {"ten": "CSRF · CSP · chặn iframe", "ok": True, "ghi_chu": "Luôn bật"},
    ]
    now = time.time()
    return out({"ok": True, "checks": checks, "idle_phut": _ADM_IDLE // 60, "toi_da_gio": _ADM_MAX // 3600,
                "ip_hien_tai": _client_ip(),
                "ip_dang_khoa": [{"ip": i, "con_lai_phut": int((t - now) / 60) + 1} for i, t in _adm_block.items() if t > now],
                "nhat_ky": list(reversed(STORE.get("audit", [])[-120:]))})

@app.post("/admin/api/security/revoke")
def adm_revoke_sessions():
    g = guard()
    if g: return g
    STORE["adm_epoch"] = _adm_epoch() + 1
    _audit("thu_hoi_phien", "đăng xuất mọi thiết bị", True)
    session.clear()
    return out({"ok": True})

@app.post("/admin/api/security/unblock")
def adm_unblock_ip():
    g = guard()
    if g: return g
    ip = str((request.get_json(silent=True) or {}).get("ip", ""))
    _adm_ok(ip); _audit("mo_khoa_ip", ip, True)
    return out({"ok": True})

class _SafeFmt(dict):
    def __missing__(self, key): return "{" + key + "}"

def _payment_msg(k):
    st = STORE["settings"]
    pk = STORE["packages"].get(k.get("package_id") or "", {})
    sec = _key_dur_sec(k); exp = k.get("expires_at")
    if exp: expiry = "đến " + str(exp)[:16].replace("T", " ")
    elif sec: expiry = "tính từ lúc kích hoạt (" + _dur_text(sec) + ")"
    else: expiry = "Vĩnh viễn ♾️"
    v = {"key": k.get("key", ""), "price": k.get("price") or "—",
         "package": k.get("package_name") or pk.get("name") or "Tuỳ chỉnh",
         "name": k.get("name") or "Quý khách", "duration": _dur_text(sec), "expiry": expiry,
         "order": k.get("order_id") or "—",
         "tool_url": st.get("tool_url") or "(link tool — admin gửi riêng)",
         "support": st.get("support") or "—", "activate_url": BASE_URL + "/makey"}
    try: return st.get("payment_template", TPL_PRETTY).format_map(_SafeFmt(v))
    except Exception: return TPL_SHORT.format_map(_SafeFmt(v))

@app.get("/admin/api/overview")
def adm_overview():
    g = guard()
    if g: return g
    keys = [k for k in STORE["keys"].values() if k.get("role") != "admin"]
    _adm_kid = STORE.get("admin_key", "")
    admk = STORE["keys"].get(_adm_kid)
    if admk is None and _adm_kid:
        admk = STORE["keys"].setdefault(_adm_kid, {"id": _adm_kid, "key": _adm_kid, "role": "admin",
                                                   "created_at": now_iso(), "status": "active"})
    admk = admk or {}
    if not admk.get("token"):
        admk["token"] = secrets.token_urlsafe(24); save_store()
    tables = []
    for c, t in TABLES.items():
        tk = stats(t.hist_list())
        pt = {}
        try:
            _eng = getattr(getattr(t, "brain", None), "engine", None)
            _seq = list(getattr(_eng, "seq", []) or [])
            _sums = list(getattr(_eng, "sums", []) or [])
            if _seq:
                _ck = analyze_chu_ky(_seq, _sums, (t.pending or {}).get("pk"))
                pt = {"du_doan": _ck.get("du_doan"), "do_tin_cay": _ck.get("do_tin_cay"),
                      "nhip": _ck.get("nhip"), "do_thuan": _ck.get("do_thuan"),
                      "trang_thai": _ck.get("trang_thai"), "muc": _ck.get("muc"),
                      "backtest": (_ck.get("backtest") or {}), "ket_luan": _ck.get("ket_luan")}
        except Exception as _e:
            pt = {"loi": str(_e)[:80]}
        tables.append({"code": c, "ten": t.name, "game": GAME_OF.get(c, ""), "bat": t.enabled, "phien_hien_tai": t.last_id,
                       "loi": t.err, "luoi_ms": t.ms,
                       "du_doan_tiep": (t.pending or {}).get("du_doan"),
                       "phan_tich": pt, "cau_auto": _cs_pub(t),
                       "ty_le_thang": tk["ty_le"], "thang": tk["win"], "thua": tk["lose"]})
    doanh_thu_orders = len(STORE["orders"])
    return {"so_key": len(keys), "da_kich_hoat": sum(1 for k in keys if k.get("activated")),
            "het_han": sum(1 for k in keys if key_status(k) == "hết hạn"),
            "dang_hoat_dong": sum(1 for k in keys if key_status(k) == "hoạt động"),
            "luot_goi_hu": sum(_to_int(k.get("calls_hu")) for k in STORE["keys"].values()),
            "luot_goi_md5": sum(_to_int(k.get("calls_md5")) for k in STORE["keys"].values()),
            "luot_goi_sunwin": sum(_to_int(k.get("calls_sunwin")) for k in STORE["keys"].values()),
            "so_goi": len(STORE["packages"]), "so_don_hang": doanh_thu_orders,
            "key_admin_console": {"key": STORE.get("admin_key", ""), "token": admk.get("token", ""),
                                   "api_history": f"/api/{admk.get('token', '')}/history/hu"},
            "doanh_thu_k": sum(_money_k(k.get("price")) for k in keys),
            "so_ctv": len(STORE.get("ctvs") or {}),
            "sap_het_han": sum(1 for k in keys if k.get("expires_ts") and 0 < k["expires_ts"] - time.time() < 86400 and key_status(k) == "hoạt động"),
            "key_theo_ngay": _keys_per_day(14),
            "gist_backup": bool(GIST_TOKEN and GIST_ID),
            "ban": tables, "cap_nhat": now_iso()}

def _keys_per_day(n=14):
    base = datetime.now(VN).date(); cnt = defaultdict(int)
    for k in STORE["keys"].values():
        if k.get("role") != "admin": cnt[(k.get("created_at") or "")[:10]] += 1
    return [[(base - timedelta(days=i)).strftime("%m-%d"), cnt[(base - timedelta(days=i)).strftime("%Y-%m-%d")]] for i in range(n - 1, -1, -1)]

@app.get("/admin/api/export.csv")
def adm_export():
    g = guard()
    if g: return g
    import csv, io
    buf = io.StringIO(); w = csv.writer(buf)
    w.writerow(["key", "khach", "goi", "gia", "trang_thai", "thoi_han", "tao_luc", "kich_hoat", "het_han", "don_hang", "nguoi_tao", "loai_game", "goi_hu", "goi_md5", "goi_sunwin"])
    for k in sorted(STORE["keys"].values(), key=lambda x: x.get("created_at", ""), reverse=True):
        if k.get("role") == "admin": continue
        w.writerow([k["key"], k.get("name", ""), k.get("package_name", ""), k.get("price", ""), key_status(k),
                    _dur_text(_key_dur_sec(k)), k.get("created_at", ""), k.get("activated_at") or "", k.get("expires_at") or "",
                    k.get("order_id", ""), k.get("by", "admin"), (k.get("game") or "all"), k.get("calls_hu", 0),
                    k.get("calls_md5", 0), k.get("calls_sunwin", 0)])
    r = make_response("\ufeff" + buf.getvalue(), 200)
    r.headers["Content-Type"] = "text/csv; charset=utf-8"
    r.headers["Content-Disposition"] = "attachment; filename=paw_keys_%s.csv" % datetime.now(VN).strftime("%Y%m%d_%H%M")
    return r

@app.post("/admin/api/keys-bulk")
def adm_bulk():
    g = guard()
    if g: return g
    d = request.get_json(silent=True) or {}
    ids = [str(x) for x in (d.get("ids") or [])][:500]; act = d.get("action"); n = 0
    for kid in ids:
        k = STORE["keys"].get(kid)
        if not k or k.get("role") == "admin": continue
        if act == "ban": k["status"] = "banned"; n += 1
        elif act == "active": k["status"] = "active"; n += 1
        elif act == "delete":
            del STORE["keys"][kid]; n += 1
            for o in STORE["orders"].values():
                if kid in o.get("keys", []): o["keys"].remove(kid)
    save_store()
    return out({"ok": True, "thong_bao": "Đã xử lý %d key" % n, "so_key": n})

# ── Gói ──
@app.get("/admin/api/packages")
def adm_pkgs():
    g = guard()
    if g: return g
    return out({"ok": True, "packages": [{**p, "hours": p.get("hours", 0), "thoi_han": _dur_text(_pkg_sec(p))} for p in STORE["packages"].values()]})

@app.post("/admin/api/packages")
def adm_pkg_edit():
    g = guard()
    if g: return g
    d = request.get_json(silent=True) or request.form
    pid = str(d.get("id", "")).strip().upper() or ("P" + uuid.uuid4().hex[:4].upper())
    if d.get("delete"):
        STORE["packages"].pop(pid, None); save_store()
        return out({"ok": True, "thong_bao": "Đã xóa gói " + pid})
    if pid not in STORE["packages"] and not d.get("name"):
        return out({"ok": False, "thong_bao": "Gói mới cần đặt tên"}, 400)
    p = STORE["packages"].setdefault(pid, {"id": pid, "name": "", "icon": "", "price": "", "days": 30, "hours": 0, "max_devices": 1, "game": "all"})
    for f in ("name", "icon", "price", "wholesale"):
        if d.get(f) is not None and str(d[f]).strip() != "": p[f] = str(d[f]).strip()
    if str(d.get("game", "")).strip().lower() in GAMES: p["game"] = str(d["game"]).strip().lower()
    if d.get("days") is not None and str(d.get("days")).strip() != "": p["days"] = min(3650, _to_int(d["days"]))
    if d.get("hours") is not None and str(d.get("hours")).strip() != "": p["hours"] = min(100000, _to_int(d["hours"]))
    if str(d.get("max_devices", "")).isdigit(): p["max_devices"] = int(d["max_devices"])
    p.setdefault("hours", 0)
    save_store()
    p["thoi_han"] = _dur_text(_pkg_sec(p))
    return out({"ok": True, "package": p})

# ── Chỉnh giá gói TRỰC TIẾP ──
@app.post("/admin/api/packages/<pid>/price")
def adm_pkg_price(pid):
    """Sửa giá của 1 gói ngay lập tức, không cần đụng tới thông tin khác.
    Body: {"price": "250K", "sync_keys": true}
    • sync_keys: đồng bộ giá mới sang những key CHƯA kích hoạt đang gắn gói này
      (key đã kích hoạt giữ nguyên giá đã bán).
    """
    g = guard()
    if g: return g
    d = request.get_json(silent=True) or request.form
    pid = (pid or "").strip().upper()
    p = STORE["packages"].get(pid)
    if not p:
        return out({"ok": False, "thong_bao": "Không tìm thấy gói " + pid}, 404)
    price = str(d.get("price", "")).strip()
    if price == "":
        return out({"ok": False, "thong_bao": "Thiếu giá mới (VD: 250K)"}, 400)
    p["price"] = price
    synced = 0
    if d.get("sync_keys"):
        for k in STORE["keys"].values():
            if k.get("role") != "admin" and k.get("package_id") == pid and not k.get("activated"):
                k["price"] = price; synced += 1
    save_store()
    p["thoi_han"] = _dur_text(_pkg_sec(p))
    msg = "Đã cập nhật giá gói %s → %s" % (pid, price) + (" · đồng bộ %d key chưa kích hoạt" % synced if synced else "")
    return out({"ok": True, "package": p, "synced_keys": synced, "thong_bao": msg})

# ── Tạo key SLL + đơn hàng (dùng chung ADMIN + CTV) ──
def create_keys_batch(d, owner="admin"):
    """Sinh key + đơn hàng. owner = 'admin' hoặc 'ctv:<username>'.
    Trả về (resp_dict, http_status)."""
    count = max(1, min(200, _to_int(d.get("count", 1), 1)))
    pk = STORE["packages"].get(str(d.get("package_id", "")).strip().upper())
    prefix = (str(d.get("prefix") or STORE["settings"]["default_prefix"]).strip()[:6]).upper() or "PAXU"
    # v12: GAME của key — client chọn, ưu tiên chọn của client => gói => tất cả
    _g = str(d.get("game", "")).strip().lower()
    _pg = str((pk or {}).get("game", "all") or "all")
    game = _g if _g in GAMES else (_pg if _pg in GAMES else "all")
    # Thời hạn: vĩnh viễn > tự nhập ngày/giờ > gói. (duration_days = tương thích bản cũ)
    has_days  = str(d.get("days", "")).strip() != ""
    has_hours = str(d.get("hours", "")).strip() != ""
    if d.get("permanent") in (True, 1, "1", "true"):
        sec, label = None, "Vĩnh viễn"
    elif has_days or has_hours:
        sec = min(3650, _to_int(d.get("days"))) * 86400 + min(100000, _to_int(d.get("hours"))) * 3600
        if sec <= 0: return {"ok": False, "thong_bao": "Nhập số ngày hoặc số giờ lớn hơn 0"}, 400
        label = "Tuỳ chỉnh · " + _dur_text(sec)
    elif str(d.get("duration_days", "")).strip() != "":
        sec = _to_int(d["duration_days"]) * 86400 or None
        label = "Tuỳ chỉnh · " + _dur_text(sec)
    elif pk:
        sec, label = _pkg_sec(pk), pk["name"]
    else:
        return {"ok": False, "thong_bao": "Chọn gói, hoặc nhập số ngày/giờ"}, 400
    price = str(d["price"]).strip() if str(d.get("price", "")).strip() else (pk["price"] if pk else "")
    name = str(d.get("name", "")).strip()
    note = str(d.get("note", ""))
    max_dev = _to_int(d.get("max_devices"), 0) or (pk.get("max_devices", 1) if pk else 1)
    oid = "DH" + datetime.now(VN).strftime("%y%m%d") + "-" + uuid.uuid4().hex[:5].upper()
    STORE["orders"][oid] = {"id": oid, "khach": name or "Khách lẻ", "package": label,
                             "price": price, "so_key": count, "ngay_tao": now_iso(),
                             "trang_thai": "mới", "thoi_han": _dur_text(sec), "keys": [],
                             "by": owner}
    created = []
    for _ in range(count):
        key = _gen_key(prefix)
        while key in STORE["keys"]: key = _gen_key(prefix)
        k = _new_key(key, prefix, {"id": pk["id"], "price": price, "days": 0} if (pk and not (has_days or has_hours)) else None, name, note, oid, game=game)
        k["price"] = price; k["max_devices"] = max_dev
        k["duration_sec"] = sec; k["duration_days"] = (sec // 86400 or None) if sec else None
        k["package_name"] = label
        k["package_id"] = pk["id"] if (pk and label == pk["name"]) else ""
        k["by"] = owner
        STORE["keys"][key] = k
        STORE["orders"][oid]["keys"].append(key)
        created.append(key)
    save_store()
    msgs = [{"key": kk, "tin_nhan": _payment_msg(STORE["keys"][kk])} for kk in created]
    return ({"ok": True, "don_hang": oid, "da_tao": len(created), "goi": label, "thoi_han": _dur_text(sec),
             "tin_nhan_thanh_toan": msgs,
             "tin_nhan_gop": "\n\n".join(m["tin_nhan"] for m in msgs) if len(msgs) > 1 else msgs[0]["tin_nhan"]}, 200)

@app.post("/admin/api/keys")
def adm_create():
    g = guard()
    if g: return g
    d = request.get_json(silent=True) or request.form
    r, st = create_keys_batch(d, "admin")
    return out(r, st)

@app.get("/admin/api/keys")
def adm_keys():
    g = guard()
    if g: return g
    ks = [_key_public(k) for k in sorted(STORE["keys"].values(), key=lambda x: x.get("created_at") or "", reverse=True)]
    return out({"ok": True, "tong": len(ks), "keys": ks})

@app.get("/admin/api/backup")
def adm_backup_dl():
    """v29: Backup JSON ĐẦY ĐỦ — key + gói + đơn + CTV + cài đặt. Nạp sang server khác là chạy ngay."""
    g = guard()
    if g: return g
    data = {"loai": "paw_tx_full_backup", "xuat_luc": now_iso(),
            "store": {k: STORE.get(k) for k in ("keys", "packages", "orders", "settings", "ctvs", "ctvlog", "ctvpays", "admin_key", "meta")}}
    _audit("backup", "tải file backup đầy đủ", True)
    return Response(json.dumps(data, ensure_ascii=False, indent=1), mimetype="application/json",
                    headers={"Content-Disposition": "attachment; filename=paw_tx_backup_%s.json" % datetime.now(VN).strftime("%Y%m%d_%H%M"),
                             "Cache-Control": "no-store"})

@app.post("/admin/api/backup/nap")
def adm_backup_nap():
    """v29: Nạp file backup — ghi đè bản ghi TRÙNG (theo id/key), THÊM cái mới, KHÔNG xoá dữ liệu hiện có."""
    g = guard()
    if g: return g
    if not _csrf_ok(): return out({"ok": False, "thong_bao": "CSRF không hợp lệ — tải lại trang rồi nạp lại"}, 403)
    j = request.get_json(silent=True) or {}
    bk = j.get("store") if isinstance(j.get("store"), dict) else j
    if not isinstance(bk, dict) or not isinstance(bk.get("keys"), dict):
        return out({"ok": False, "thong_bao": "File không đúng định dạng backup (thiếu keys) — hãy dùng file tải từ nút Backup JSON"}, 400)
    n_k = n_p = n_o = n_c = 0
    for key, rec in bk["keys"].items():
        if isinstance(rec, dict):
            STORE["keys"][str(key).upper()] = rec; n_k += 1
    for k in ("packages", "orders", "ctvs", "ctvpays"):
        src = bk.get(k)
        if isinstance(src, dict):
            for rid, rec in src.items():
                if isinstance(rec, dict):
                    STORE[k][str(rid)] = rec
                    if k == "packages": n_p += 1
                    elif k == "orders": n_o += 1
                    else: n_c += 1
    if isinstance(bk.get("settings"), dict): STORE["settings"].update(bk["settings"])
    if isinstance(bk.get("ctvlog"), list): STORE["ctvlog"] = (list(bk["ctvlog"]) + list(STORE.get("ctvlog") or []))[:2000]
    save_store()
    _audit("nap_backup", "%d key · %d gói · %d đơn · %d CTV" % (n_k, n_p, n_o, n_c), True)
    return out({"ok": True, "thong_bao": "Đã nạp %d key · %d gói · %d đơn · %d CTV từ backup (ghi đè trùng, thêm mới, không xoá)" % (n_k, n_p, n_o, n_c)})

@app.post("/admin/api/keys/<kid>")
def adm_edit(kid):
    g = guard()
    if g: return g
    d = request.get_json(silent=True) or request.form
    for k in STORE["keys"].values():
        if k["id"] == kid or k["key"] == kid:
            if "name"  in d: k["name"] = str(d["name"])
            if "price" in d: k["price"] = str(d["price"])
            if "note"  in d: k["note"] = str(d["note"])
            if d.get("status") in ("banned", "active"): k["status"] = d["status"]
            if d.get("max_devices") and str(d["max_devices"]).isdigit(): k["max_devices"] = int(d["max_devices"])
            _ext = _to_int(d.get("extend_days")) * 86400 + _to_int(d.get("extend_hours")) * 3600
            if _ext:
                if k.get("activated") and k.get("expires_ts"):
                    k["expires_ts"] = max(k["expires_ts"], time.time()) + _ext
                    k["expires_at"] = datetime.fromtimestamp(k["expires_ts"], VN).replace(microsecond=0).isoformat()
                    k["duration_sec"] = (_key_dur_sec(k) or 0) + _ext
                elif not k.get("activated") and _key_dur_sec(k):
                    k["duration_sec"] = _key_dur_sec(k) + _ext
                k["duration_days"] = (k["duration_sec"] // 86400 or None) if k.get("duration_sec") else k.get("duration_days")
            if d.get("reset_calls"):
                k["calls_hu"] = 0; k["calls_md5"] = 0; k["devices"] = {}
            if d.get("reset_device"):
                for _dv in (k.get("devices") or {}).values(): _dv["device_id"] = None
            if d.get("revoke_activation"):
                k["activated"] = False; k["activated_at"] = None; k["token"] = None
                k["devices"] = {}; k["expires_ts"] = None; k["expires_at"] = None
                if k.get("duration_sec") is None and k.get("duration_days"): k["duration_sec"] = k["duration_days"] * 86400
            save_store()
            return out({"ok": True, "key": _key_public(k), "tin_nhan_thanh_toan": _payment_msg(k)})
    return out({"ok": False, "thong_bao": "Không tìm thấy key"}, 404)

@app.post("/admin/api/keys/<kid>/delete")
def adm_del(kid):
    g = guard()
    if g: return g
    k = STORE["keys"].get(kid)
    if k and k.get("role") != "admin":
        del STORE["keys"][kid]
        for o in STORE["orders"].values():
            if kid in o.get("keys", []): o["keys"].remove(kid)
        save_store()
        return out({"ok": True, "thong_bao": "Đã xóa " + kid})
    return out({"ok": False, "thong_bao": "Không tìm thấy key"}, 404)

@app.get("/admin/api/orders")
def adm_orders():
    g = guard()
    if g: return g
    ords = sorted(STORE["orders"].values(), key=lambda o: o.get("ngay_tao") or "", reverse=True)
    for o in ords:
        o["trang_thai_thuc"] = {kk: key_status(STORE["keys"][kk]) for kk in o["keys"] if kk in STORE["keys"]}
    return out({"ok": True, "tong": len(ords), "don_hang": ords})

@app.post("/admin/api/orders/<oid>")
def adm_order_act(oid):
    g = guard()
    if g: return g
    o = STORE["orders"].get(oid)
    if not o: return out({"ok": False, "thong_bao": "Không có đơn hàng"}, 404)
    d = request.get_json(silent=True) or request.form
    if d.get("delete"):
        for kk in o["keys"]: STORE["keys"].pop(kk, None)
        del STORE["orders"][oid]; save_store()
        return out({"ok": True, "thong_bao": "Đã xóa đơn + toàn bộ key của đơn"})
    if d.get("status"): o["trang_thai"] = str(d["status"])
    if d.get("bill_ok"): o["bill_ok"] = True
    save_store()
    return out({"ok": True, "don_hang": o})

@app.route("/admin/api/settings", methods=["GET", "POST"])
def adm_settings():
    g = guard()
    if g: return g
    if request.method == "POST":
        d = request.get_json(silent=True) or request.form
        for f in ("payment_template", "default_prefix"):
            if d.get(f) and str(d[f]).strip(): STORE["settings"][f] = str(d[f]).strip() if f == "default_prefix" else str(d[f])
        for f in ("tool_url", "support"):
            if f in d: STORE["settings"][f] = str(d[f]).strip()
        save_store()
    st = dict(STORE["settings"])
    st["preview"] = _payment_msg({"key": "PAXU-A7K3-M9ZD-2F9T", "price": "250K", "name": "Anh Tú",
                                   "package_name": "Gói 3 Ngày", "duration_sec": 3 * 86400,
                                   "order_id": "DH260101-AB12C", "expires_at": None})
    return out({"ok": True, "settings": st, "templates": TEMPLATES, "template_names": TEMPLATE_NAMES})

@app.get("/admin/api/history/<code>")
def adm_history_api(code):
    g = guard()
    if g: return g
    code = code.lower()
    if code not in URLS: return out({"ok": False, "thong_bao": "hu, md5 hoặc sunwin"}, 404)
    t, err = table_or_error(code)
    if err: return err
    try: limit = max(1, min(HIST_MAX, int(request.args.get("limit", HIST_MAX))))
    except Exception: limit = HIST_MAX
    res = view_history(t, limit)
    m = view_main(t)
    res["phien_hien_tai"] = m["phien_hien_tai"]; res["phien_truoc"] = m["phien_truoc"]
    res["che_do_cau"] = ((t.pending or {}).get("pk") or {}).get("regime")
    res["phan_tich_cau"] = analyze_cau(list(t.brain.engine.seq))
    _pk = (t.pending or {}).get("pk") or {}
    res["cau_so"] = _pk.get("cau_so") or _cau_so_str(list(t.brain.engine.seq))
    res["cau_phan_tich"] = []
    try: res["chu_ky"] = analyze_chu_ky(list(t.brain.engine.seq), list(getattr(t.brain.engine, "sums", [])), _pk)
    except Exception as _e: res["chu_ky"] = {"da_du_du_lieu": False, "ghi_chu": "lỗi phân tích: %s" % _e}
    # v19: chu kỳ NGẮN/TRUNG/DÀI — lấy từ dự đoán đang treo (pk) hoặc lần predict cuối
    res["cau_nhanh"] = ((t.pending or {}).get("pk") or {}).get("cau_nhanh"); res["cau_v32"] = ((t.pending or {}).get("pk") or {}).get("cau_v32")
    res["chu_ky_3_tang"] = ((t.pending or {}).get("pk") or {}).get("chu_ky_3_tang") \
        or getattr(t.brain, "last_cycle", None) or {"da_du_du_lieu": False}
    return out(res)

@app.route("/admin/api/history/<code>/reset", methods=["POST"])
def adm_history_reset(code):
    """v19 — XOÁ LỊCH SỬ CỦA 1 BÀN (Hũ / MD5 / Sunwin).
    Xoá: bảng lịch sử đã chấm + file lưu lâu dài + brain (học lại từ đầu).
    KHÔNG đụng nguồn/API nhà cái — phiên vẫn chạy bình thường, history tích luỹ lại từ đó."""
    g = guard()
    if g: return g
    code = code.lower()
    if code not in URLS: return out({"ok": False, "thong_bao": "bàn không hợp lệ"}, 404)
    t, err = table_or_error(code)
    if err: return err
    with t.lock:
        t.hist.clear()
        t.brain = Brain()          # học lại từ đầu, không chấm điểm lại dữ liệu cũ
        t.pending = None
        t.ready = True             # giữ last_id nên phiên mới tiếp tục được chấm bình thường
    t.save_history()               # ghi đè store[code] = [] — gộp code vẫn nguyên
    t._pend()
    return out({"ok": True, "thong_bao": "Đã xoá lịch sử " + NAMES[code]})

# ═══════════════════════════════════════════════════════════════════════════════
#  CTV — CỘNG TÁC VIÊN. Admin tạo tk + cấp quyền; CTV bán key bên dưới,
#  mỗi key gắn tài khoản CTV; admin theo dõi chi tiết, hạn mức, nhật ký.
# ═══════════════════════════════════════════════════════════════════════════════
CTV_PERM_DEFS = [
    ("create_key",   "Tạo key"),
    ("lock_key",     "Khóa / mở key do mình tạo"),
    ("extend_key",   "Cộng thời hạn key do mình tạo"),
    ("custom_price", "Tự nhập giá bán khác giá gói"),
    ("see_calls",    "Xem lượt gọi API của key"),
]
DEFAULT_CTV_PERMS = {"create_key": True, "lock_key": False, "extend_key": False,
                     "custom_price": False, "see_calls": False}

def _hash_pw(pw, salt=None):
    salt = salt or secrets.token_hex(8)
    h = hmac.new(salt.encode(), (pw or "").encode(), hashlib.sha256).hexdigest()
    return "%s$%s" % (salt, h)

def _check_pw(pw, stored):
    try: ok = hmac.compare_digest(_hash_pw(pw, str(stored or "").split("$", 1)[0]).split("$", 1)[1],
                                  str(stored or "").split("$", 1)[1])
    except Exception: ok = False
    return ok

def _pkg_list(v):
    if isinstance(v, (list, tuple)): return sorted({str(x).strip().upper() for x in v if str(x).strip()})
    return sorted({x.strip().upper() for x in str(v or "").split(",") if x.strip()})

def _money_k(s):
    """'250K'/'2.000K' → số K gần đúng để ước doanh thu (chỉ để hiển thị)."""
    return _to_int(str(s or "").lower().replace("k", "").replace(".", "").replace(",", "").strip() or "0")

def _ctv_log(u, action, detail=""):
    try:
        log = STORE.setdefault("ctvlog", [])
        log.append({"ctv": u, "action": action, "detail": str(detail)[:200], "at": now_iso()})
        del log[:-500]
    except Exception: pass

SETTLE_FROM = min(22, max(0, _to_int(os.getenv("SETTLE_FROM", "20"), 20)))   # mở khung thu tiền
SETTLE_TO   = min(23, max(1, _to_int(os.getenv("SETTLE_TO", "22"), 22)))     # CHỐT: quá giờ này còn nợ → thu hồi key
SETTLE_LABEL = "%02d:00–%02d:00" % (SETTLE_FROM, SETTLE_TO)

def _ctv_outstanding(u):
    """Đơn còn nợ theo FIFO: tiền CTV đã trả trừ vào đơn cũ nhất trước."""
    c = (STORE.get("ctvs") or {}).get(u) or {}
    left = _to_int(c.get("paid_k")); res = []
    for o in sorted((o for o in STORE["orders"].values() if o.get("by") == "ctv:" + u), key=lambda o: o.get("ngay_tao", "")):
        cost = _to_int(o.get("cost_k"))
        if left >= cost: left -= cost; continue
        res.append((o, cost - left)); left = 0
    return res

def _ctv_debt_info(c):
    u = c["username"]; now = datetime.now(VN); today = now.strftime("%Y-%m-%d")
    out_ = _ctv_outstanding(u)
    no = sum(r for _, r in out_)
    qua = sum(r for o, r in out_ if (o.get("ngay_tao") or "")[:10] < today
              or (now.hour >= SETTLE_TO and (o.get("ngay_tao") or "")[:10] == today))
    lim = c.get("credit_limit_k"); lim = 500 if lim is None else _to_int(lim)
    mine = [o for o in STORE["orders"].values() if o.get("by") == "ctv:" + u]
    op = _open_slip(u); cho_duyet = bool(op and op.get("status") == "cho_duyet")
    dl = now.replace(hour=SETTLE_TO, minute=0, second=0, microsecond=0)
    lock = c.get("debt_lock")
    ly_do = ""
    if lock:
        ly_do = "Đã THU HỒI %d key + khóa chức năng vì nợ quá hạn — thanh toán, bấm \"Đã thanh toán\" và chờ admin duyệt để mở lại toàn bộ" % _to_int(lock.get("keys"))
    elif qua > 0:
        ly_do = "Còn nợ quá hạn %dK — thanh toán cho admin để mở lại quyền tạo key" % qua
    return {"no_k": no, "qua_han_k": qua, "han_muc_k": lim, "con_duoc_no_k": max(0, lim - no),
            "da_tra_k": _to_int(c.get("paid_k")), "tong_nhap_k": sum(_to_int(o.get("cost_k")) for o in mine),
            "don_chua_bill": sum(1 for o in mine if not o.get("bill")),
            "khoa_tao_key": qua > 0 or bool(lock), "ly_do": ly_do, "khung_thu_tien": SETTLE_LABEL,
            "chot": "%02d:00" % SETTLE_TO, "giay_con_lai": max(0, int((dl - now).total_seconds())) if now < dl else 0,
            "thu_hoi": bool(lock), "cho_duyet": cho_duyet}

# ═══════════════════════════════════════════════════════════════════════════════
#  v9 · THANH TOÁN CTV — Đơn thanh toán điện tử + QR BIDV VietQR + admin duyệt tay
#       + TỰ ĐỘNG THU HỒI toàn bộ key & khóa chức năng khi quá hạn chưa thanh toán
# ═══════════════════════════════════════════════════════════════════════════════
PAY_BANK = {"ten": os.getenv("PAY_BANK_NAME", "BIDV"),
            "ten_day_du": os.getenv("PAY_BANK_FULL", "Ngân hàng TMCP Đầu tư và Phát triển Việt Nam"),
            "bin": os.getenv("PAY_BIN", "970418"),
            "stk": os.getenv("PAY_ACC", "8970267100"),
            "chu_tk": os.getenv("PAY_HOLDER", "NGUYEN VAN HOA")}
PAY_QR_B64 = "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/wBRXX5nJ9lWc8vrPypy+s/KgrG9iuQ/1Fdfmcn2U9iuQ/1Fdfmcn2VZzy+s/KnL6z8qCt/C8Yv0WY2KSSyXRkbK+BznOpJAABI3ZJ0rBszjdLh1+jYxz3voahrWtGy4mN2gB4rNcvrPyppBXBhmMX6LMLHJLZLmxjK+Auc6jkAAEjSSTyqwfMmOkxC9sja573UM7Q1o2STG7QA8VmNH0rU9kFY7sVyHpqxXX5lJ9lZTFMYv8eT2d8lkujWNrIXOc6kkAADxsn3Ksj16SflTXrKDUIiICxuTNc7Hbo1gcXGllAA6knkKySFBWM7Fch3/ABFdfmcn2V38exe/sv1tc+x3QNbUxEk0cnQc4/sqynXrPypr1lBj8gaX2G5NYHOc6mlAA6k+4KrX9iuQ/wBRXX5nJ9lWcaTXrPyoK0rPi+QMu1E51juoAnYSTRydPdD+yrIbsC601obskwyAAdd+5K7nL6ymkFY5xXId/wARXX5nJ9laexXIf6iuvzOT7Ks516ynL6z8qCtG04vf2XOkc6x3UATMJJo5P6Q/sqyStBNtnABJMLhofirta9BTSCs6jxbIG10BNiuoAkbv+85PT+KrMR1Tl9Z+VahA0uC4DdDUADZ8m79hXOiCs9uLX/7og/cK668rv8Ck/pfiqyyn/wAhHvf3o/Yt+vWflWoQNLjqP8hJ+Kf2LkQoKz5cWyD7ovd9w7rrypP4HL/S/FVktMCLZEDsEQga/wBldrl9Z+VNIK0K7FsgdcJyLHdSDK4/gcn9I/2VZTQAihpwRoiNvQ/EFzaO+61HZAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBETaAibTaAiIgIiICIiAibRAREQETaICIiAiJtARNptAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQdG+1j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"      # ảnh QR tĩnh dự phòng (nếu trình duyệt không vẽ được QR động)

def _emv(tag, val): return "%s%02d%s" % (tag, len(val), val)

def _crc16(s):
    crc = 0xFFFF
    for ch in s.encode():
        crc ^= ch << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return "%04X" % crc

def vietqr_payload(amount_vnd, content):
    """Chuỗi VietQR động (chuẩn Napas247 / EMVCo) — điền sẵn số tiền + nội dung chuyển khoản."""
    guid = (_emv("00", "A000000727")
            + _emv("01", _emv("00", PAY_BANK["bin"]) + _emv("01", PAY_BANK["stk"]))
            + _emv("02", "QRIBFTTA"))
    body = _emv("00", "01") + _emv("01", "12") + _emv("38", guid) + _emv("53", "704")
    if amount_vnd and amount_vnd > 0: body += _emv("54", str(int(amount_vnd)))
    body += _emv("58", "VN")
    content = "".join(ch for ch in str(content or "").upper() if ch.isalnum() or ch == " ")[:25]
    if content: body += _emv("62", _emv("08", content))
    body += "6304"
    return body + _crc16(body)

def _ctv_slips(u):
    return sorted((s for s in (STORE.get("ctvpays") or {}).values() if s.get("ctv") == u),
                  key=lambda s: s.get("created_at", ""), reverse=True)

def _open_slip(u):
    for s in _ctv_slips(u):
        if s.get("status") in ("cho_ck", "cho_duyet"): return s
    return None

def _new_slip_id():
    pays = STORE.setdefault("ctvpays", {})
    while True:
        sid = "TT" + datetime.now(VN).strftime("%d%m") + "".join(secrets.choice("ABCDEFGHJKLMNPQRSTUVWXYZ23456789") for _ in range(4))
        if sid not in pays: return sid

def _ensure_slip(c):
    """Mỗi CTV tối đa 1 phiếu đang mở. Phiếu 'chờ chuyển khoản' tự cập nhật theo công nợ hiện tại."""
    u = c["username"]; inf = _ctv_debt_info(c); cur = _open_slip(u)
    if cur and cur["status"] == "cho_duyet": return cur
    if inf["no_k"] <= 0:
        if cur: cur["status"] = "huy"; cur["admin_note"] = "Hết nợ"; save_store()
        return None
    if cur and _to_int(cur.get("amount_k")) == inf["no_k"]: return cur
    if cur: cur["status"] = "huy"; cur["admin_note"] = "Công nợ đổi → phiếu mới"
    sid = _new_slip_id()
    s = {"id": sid, "ctv": u, "amount_k": inf["no_k"], "status": "cho_ck", "created_at": now_iso(),
         "noi_dung": "PAW" + sid, "bill": "", "note": "", "paid_at": "", "approved_at": "", "admin_note": "", "got_k": 0,
         "orders": [{"id": o["id"], "khach": o.get("khach", ""), "con_no_k": r} for o, r in _ctv_outstanding(u)][:60]}
    pays = STORE.setdefault("ctvpays", {}); pays[sid] = s
    if len(pays) > 800:      # dọn phiếu cũ đã xong
        for k_ in sorted((k for k, v in pays.items() if v["status"] in ("da_duyet", "tu_choi", "huy")),
                         key=lambda k: pays[k].get("created_at", ""))[:len(pays) - 700]:
            pays.pop(k_, None)
    save_store()
    return s

def _slip_view(s):
    if not s: return None
    amt = _to_int(s.get("amount_k")); sid = s["id"]
    c = (STORE.get("ctvs") or {}).get(s.get("ctv")) or {}
    return {"id": sid, "ma": "TT-%s-%s" % (sid[2:6], sid[6:]), "ctv": s.get("ctv"), "ctv_ten": c.get("name", ""),
            "so_tien_k": amt, "noi_dung": s.get("noi_dung", ""), "trang_thai": s.get("status"),
            "tao_luc": s.get("created_at"), "bao_luc": s.get("paid_at", ""), "duyet_luc": s.get("approved_at", ""),
            "bill": s.get("bill", ""), "ghi_chu": s.get("note", ""), "ghi_chu_admin": s.get("admin_note", ""),
            "thuc_nhan_k": _to_int(s.get("got_k")), "don": s.get("orders", []),
            "payload": vietqr_payload(amt * 1000, s.get("noi_dung", "")) if s.get("status") in ("cho_ck", "cho_duyet") else ""}

# ── THU HỒI / KHÔI PHỤC KEY THEO CÔNG NỢ ──
def _ctv_revoke_all(c):
    u = c["username"]; n = 0; ts = time.time()
    for k in STORE["keys"].values():
        if k.get("by") == "ctv:" + u and k.get("status") != "banned" and key_status(k) != "hết hạn":
            k["status"] = "banned"; k["revoked_debt"] = True; k["revoked_ts"] = ts; n += 1
    return n

def _ctv_restore_all(c):
    u = c["username"]; n = 0; now = time.time()
    for k in STORE["keys"].values():
        if k.get("by") == "ctv:" + u and k.get("revoked_debt"):
            gap = max(0, now - (k.get("revoked_ts") or now))
            if k.get("expires_ts") and k["expires_ts"] > (k.get("revoked_ts") or now):   # bù thời gian bị thu hồi cho khách
                k["expires_ts"] += gap
                k["expires_at"] = datetime.fromtimestamp(k["expires_ts"], VN).replace(microsecond=0).isoformat()
            k["status"] = "active"; k.pop("revoked_debt", None); k.pop("revoked_ts", None); n += 1
    return n

def _ctv_enforce(c):
    """Quá hạn + chưa báo thanh toán → thu hồi TOÀN BỘ key + khóa chức năng.
       Hết nợ quá hạn (admin đã duyệt/thu tiền) → mở lại key + chức năng."""
    u = c["username"]; inf = _ctv_debt_info(c); op = _open_slip(u)
    pending = bool(op and op.get("status") == "cho_duyet"); changed = False
    if inf["qua_han_k"] > 0 and not pending and not c.get("debt_lock"):
        n = _ctv_revoke_all(c)
        c["debt_lock"] = {"at": now_iso(), "keys": n, "qua_han_k": inf["qua_han_k"]}
        _ctv_log(u, "auto_thu_hoi", "%d key · quá hạn %dK" % (n, inf["qua_han_k"])); changed = True
    elif inf["qua_han_k"] <= 0 and c.get("debt_lock"):
        n = _ctv_restore_all(c); c.pop("debt_lock", None)
        _ctv_log(u, "auto_mo_lai", "%d key được khôi phục" % n); changed = True
    if changed: save_store()
    return changed

def _ctv_enforce_loop():
    while True:
        try:
            for c in list((STORE.get("ctvs") or {}).values()): _ctv_enforce(c)
        except Exception: pass
        time.sleep(30)

# ── CTV · API thanh toán ──
@app.get("/pay/qr.jpg")
def pay_qr_static():
    r = make_response(base64.b64decode(PAY_QR_B64), 200)
    r.headers["Content-Type"] = "image/jpeg"; r.headers["Cache-Control"] = "public, max-age=86400"
    return r

@app.get("/ctv/api/pay")
def ctv_pay():
    c, g = ctv_guard()
    if g: return g
    s = _ensure_slip(c); cur_id = s["id"] if s else ""
    hist = [_slip_view(x) for x in _ctv_slips(c["username"]) if x["status"] in ("da_duyet", "tu_choi") and x["id"] != cur_id][:10]
    return out({"ok": True, "cong_no": _ctv_debt_info(c), "phieu": _slip_view(s), "lich_su": hist, "bank": PAY_BANK})

@app.post("/ctv/api/pay/<pid>/paid")
def ctv_pay_paid(pid):
    c, g = ctv_guard()
    if g: return g
    s = (STORE.get("ctvpays") or {}).get(pid)
    if not s or s.get("ctv") != c["username"]: return out({"ok": False, "thong_bao": "Không tìm thấy phiếu của bạn"}, 404)
    if s["status"] != "cho_ck": return out({"ok": False, "thong_bao": "Phiếu này không ở trạng thái chờ chuyển khoản"}, 400)
    d = request.get_json(silent=True) or request.form
    bill = str(d.get("bill", "")).strip()
    if len(bill) < 4: return out({"ok": False, "thong_bao": "Nhập mã giao dịch / link ảnh bill chuyển khoản (tối thiểu 4 ký tự)"}, 400)
    s["status"] = "cho_duyet"; s["bill"] = bill[:300]; s["note"] = str(d.get("note", "")).strip()[:200]; s["paid_at"] = now_iso()
    _ctv_log(c["username"], "bao_da_thanh_toan", "%s · %dK" % (pid, _to_int(s.get("amount_k")))); save_store()
    return out({"ok": True, "thong_bao": "✅ Đã gửi — chờ admin kiểm tra tiền & duyệt. Trong lúc chờ, key của bạn không bị thu hồi."})

@app.post("/ctv/api/pay/<pid>/undo")
def ctv_pay_undo(pid):
    c, g = ctv_guard()
    if g: return g
    s = (STORE.get("ctvpays") or {}).get(pid)
    if not s or s.get("ctv") != c["username"]: return out({"ok": False, "thong_bao": "Không tìm thấy phiếu của bạn"}, 404)
    if s["status"] != "cho_duyet": return out({"ok": False, "thong_bao": "Phiếu không ở trạng thái chờ duyệt"}, 400)
    s["status"] = "cho_ck"; s["paid_at"] = ""
    _ctv_log(c["username"], "huy_bao_thanh_toan", pid); save_store()
    return out({"ok": True, "thong_bao": "Đã hủy báo — bạn có thể sửa bill rồi gửi lại"})

# ── ADMIN · duyệt thanh toán ──
@app.get("/admin/api/pays")
def adm_pays():
    g = guard()
    if g: return g
    allp = sorted((STORE.get("ctvpays") or {}).values(), key=lambda s: s.get("paid_at") or s.get("created_at", ""), reverse=True)
    pend = [s for s in allp if s["status"] == "cho_duyet"]
    if request.args.get("brief"): return out({"ok": True, "cho_duyet": len(pend)})
    return out({"ok": True, "cho_duyet": [_slip_view(s) for s in pend],
                "lich_su": [_slip_view(s) for s in allp if s["status"] in ("da_duyet", "tu_choi")][:40]})

@app.post("/admin/api/pays/<pid>")
def adm_pay_act(pid):
    g = guard()
    if g: return g
    s = (STORE.get("ctvpays") or {}).get(pid)
    if not s: return out({"ok": False, "thong_bao": "Không có phiếu " + pid}, 404)
    if s["status"] != "cho_duyet": return out({"ok": False, "thong_bao": "Phiếu không ở trạng thái chờ duyệt"}, 400)
    d = request.get_json(silent=True) or request.form
    act = str(d.get("action", "")); note = str(d.get("note", "")).strip()[:200]
    c = (STORE.get("ctvs") or {}).get(s["ctv"])
    if act == "approve":
        amt = _to_int(d.get("amount_k")) or _to_int(s.get("amount_k"))
        if amt <= 0: return out({"ok": False, "thong_bao": "Số tiền thực nhận phải > 0"}, 400)
        if c:
            c["paid_k"] = _to_int(c.get("paid_k")) + amt
            c.setdefault("payments", []).append({"at": now_iso(), "amount_k": amt, "note": ("Phiếu %s %s" % (pid, note)).strip()[:120]})
            del c["payments"][:-100]
        s["status"] = "da_duyet"; s["approved_at"] = now_iso(); s["got_k"] = amt; s["admin_note"] = note
        _ctv_log(s["ctv"], "admin_duyet_tt", "%s · %dK" % (pid, amt)); save_store()
        restored = bool(c and _ctv_enforce(c) and not c.get("debt_lock"))
        inf = _ctv_debt_info(c) if c else {"no_k": 0}
        return out({"ok": True, "thong_bao": "Đã duyệt %dK · còn nợ %dK%s" % (amt, inf["no_k"], " · đã MỞ LẠI key + chức năng" if restored else "")})
    if act == "reject":
        s["status"] = "tu_choi"; s["approved_at"] = now_iso(); s["admin_note"] = note or "Không nhận được tiền"
        _ctv_log(s["ctv"], "admin_tu_choi_tt", pid); save_store()
        if c: _ctv_enforce(c)
        locked = bool(c and c.get("debt_lock"))
        return out({"ok": True, "thong_bao": "Đã từ chối phiếu" + (" · CTV đang quá hạn → key đã bị THU HỒI" if locked else "")})
    return out({"ok": False, "thong_bao": "action phải là approve hoặc reject"}, 400)

def ctv_authed():
    u = session.get("ctv")
    if not u: return None
    c = (STORE.get("ctvs") or {}).get(u)
    return c if (c and c.get("status") == "active") else None

def ctv_guard():
    c = ctv_authed()
    if not c: return None, out({"ok": False, "loi": "unauthorized", "thong_bao": "Chưa đăng nhập CTV"}, 401)
    try: _ctv_enforce(c)
    except Exception: pass
    return c, None

def _ctv_public(c):
    u = c["username"]
    keys = [k for k in STORE["keys"].values() if k.get("by") == "ctv:" + u]
    return {"username": u, "ten": c.get("name", ""),
            "trang_thai": "hoạt động" if c.get("status") == "active" else "bị khóa",
            "quyen": dict(DEFAULT_CTV_PERMS, **(c.get("perms") or {})),
            "goi_duoc_cap": c.get("allowed_packages", []),
            "prefix": c.get("key_prefix", ""), "hoa_hong": c.get("commission_pct", 0),
            "cap_key_ngay": c.get("max_keys_per_day", 0), "ghi_chu": c.get("note", ""),
            "ngay_tao": c.get("created_at"),
            "don_hang": sum(1 for o in STORE["orders"].values() if o.get("by") == "ctv:" + u),
            "so_key": len(keys),
            "da_kich_hoat": sum(1 for k in keys if k.get("activated")),
            "dang_hoat_dong": sum(1 for k in keys if key_status(k) == "hoạt động"),
            "het_han": sum(1 for k in keys if key_status(k) == "hết hạn"),
            "doanh_thu_gan_key": sum(_money_k(k.get("price")) for k in keys),
            "han_muc_k": _ctv_debt_info(c)["han_muc_k"], "no_k": _ctv_debt_info(c)["no_k"],
            "qua_han_k": _ctv_debt_info(c)["qua_han_k"], "don_chua_bill": _ctv_debt_info(c)["don_chua_bill"],
            "thu_hoi": bool(c.get("debt_lock")), "cho_duyet": _ctv_debt_info(c)["cho_duyet"]}

# ── ADMIN · quản lý CTV ──
@app.get("/admin/api/ctvs")
def adm_ctvs():
    g = guard()
    if g: return g
    lst = [_ctv_public(c) for c in (STORE.get("ctvs") or {}).values()]
    lst.sort(key=lambda x: x["username"])
    return out({"ok": True, "tong": len(lst), "ctvs": lst})

@app.post("/admin/api/ctvs")
def adm_ctv_new():
    g = guard()
    if g: return g
    d = request.get_json(silent=True) or request.form
    u = str(d.get("username", "")).strip().lower()
    pw = str(d.get("password", "")).strip()
    if not 3 <= len(u) <= 20 or not all(ch in "abcdefghijklmnopqrstuvwxyz0123456789._" for ch in u):
        return out({"ok": False, "thong_bao": "Username 3-20 ký tự (a-z, 0-9, dấu chấm, gạch dưới)"}, 400)
    if u in (STORE.get("ctvs") or {}): return out({"ok": False, "thong_bao": "Username đã tồn tại"}, 400)
    if len(pw) < 4: return out({"ok": False, "thong_bao": "Mật khẩu tối thiểu 4 ký tự"}, 400)
    ctv = {"username": u, "password_hash": _hash_pw(pw), "name": (str(d.get("name", "")).strip() or u)[:60],
           "status": "active", "created_at": now_iso(), "note": str(d.get("note", ""))[:300],
           "perms": dict(DEFAULT_CTV_PERMS, **{k: bool(v) for k, v in (d.get("perms") or {}).items()}),
           "allowed_packages": _pkg_list(d.get("allowed_packages")),
           "key_prefix": str(d.get("key_prefix", "")).strip()[:6].upper(),
           "commission_pct": min(100, _to_int(d.get("commission_pct"))),
           "max_keys_per_day": _to_int(d.get("max_keys_per_day")),
           "credit_limit_k": _to_int(d.get("credit_limit_k"), 500) if str(d.get("credit_limit_k", "")).strip() != "" else 500,
           "paid_k": 0, "payments": []}
    STORE.setdefault("ctvs", {})[u] = ctv
    _ctv_log(u, "created_by_admin")
    save_store()
    return out({"ok": True, "ctv": _ctv_public(ctv), "thong_bao": "Đã tạo CTV " + u})

@app.post("/admin/api/ctvs/<u>")
def adm_ctv_edit(u):
    g = guard()
    if g: return g
    cur = (STORE.get("ctvs") or {}).get(u)
    if not cur: return out({"ok": False, "thong_bao": "Không có CTV " + u}, 404)
    d = request.get_json(silent=True) or request.form
    if d.get("delete"):
        del STORE["ctvs"][u]; _ctv_log(u, "deleted_by_admin"); save_store()
        return out({"ok": True, "thong_bao": "Đã xóa CTV " + u + " (key cũ vẫn giữ nguyên, đã gắn nhãn CTV " + u + ")"})
    if d.get("name") is not None: cur["name"] = str(d["name"]).strip()[:60]
    pw = str(d.get("password", "")).strip()
    if pw and len(pw) < 4:
        return out({"ok": False, "thong_bao": "Mật khẩu tối thiểu 4 ký tự"}, 400)
    if pw:
        cur["password_hash"] = _hash_pw(pw)
        _ctv_log(u, "password_reset_by_admin")
    if d.get("status") in ("active", "locked"):
        cur["status"] = d["status"]
        _ctv_log(u, "unlocked_by_admin" if d["status"] == "active" else "locked_by_admin")
    if d.get("max_keys_per_day") is not None: cur["max_keys_per_day"] = _to_int(d["max_keys_per_day"])
    if str(d.get("credit_limit_k", "")).strip() != "": cur["credit_limit_k"] = _to_int(d["credit_limit_k"])
    if d.get("commission_pct") is not None: cur["commission_pct"] = min(100, _to_int(d["commission_pct"]))
    if d.get("key_prefix") is not None: cur["key_prefix"] = str(d["key_prefix"]).strip()[:6].upper()
    if d.get("allowed_packages") is not None: cur["allowed_packages"] = _pkg_list(d["allowed_packages"])
    if isinstance(d.get("perms"), dict):
        p = cur.setdefault("perms", {})
        for k2, v2 in d["perms"].items(): p[k2] = bool(v2)
    if d.get("note") is not None: cur["note"] = str(d["note"])[:300]
    save_store()
    return out({"ok": True, "ctv": _ctv_public(cur), "thong_bao": "Đã lưu CTV " + u})

@app.post("/admin/api/ctvs/<u>/collect")
def adm_ctv_collect(u):
    """Admin xác nhận ĐÃ THU tiền của CTV (cộng vào số đã trả, trừ nợ theo đơn cũ nhất)."""
    g = guard()
    if g: return g
    c = (STORE.get("ctvs") or {}).get(u)
    if not c: return out({"ok": False, "thong_bao": "Không có CTV " + u}, 404)
    d = request.get_json(silent=True) or request.form
    amt = _to_int(d.get("amount_k"))
    if amt <= 0: return out({"ok": False, "thong_bao": "Nhập số tiền đã thu (đơn vị K) lớn hơn 0"}, 400)
    c["paid_k"] = _to_int(c.get("paid_k")) + amt
    c.setdefault("payments", []).append({"at": now_iso(), "amount_k": amt, "note": str(d.get("note", ""))[:120]})
    del c["payments"][:-100]
    _ctv_log(u, "collect", "%dK" % amt); save_store()
    _ctv_enforce(c)
    inf = _ctv_debt_info(c)
    return out({"ok": True, "cong_no": inf, "thong_bao": "Đã ghi thu %dK · còn nợ %dK" % (amt, inf["no_k"])})

@app.get("/admin/api/ctvs/<u>")
def adm_ctv_detail(u):
    """Chi tiết 1 CTV: profile + toàn bộ key + đơn + nhật ký + key theo ngày."""
    g = guard()
    if g: return g
    cur = (STORE.get("ctvs") or {}).get(u)
    if not cur: return out({"ok": False, "thong_bao": "Không có CTV " + u}, 404)
    keys = [_key_public(k) for k in sorted((k for k in STORE["keys"].values() if k.get("by") == "ctv:" + u),
            key=lambda x: x.get("created_at", ""), reverse=True)]
    ords = sorted((o for o in STORE["orders"].values() if o.get("by") == "ctv:" + u),
                  key=lambda o: o.get("ngay_tao", ""), reverse=True)[:30]
    log = [L for L in reversed(STORE.get("ctvlog", [])[-500:]) if L.get("ctv") == u][:80]
    days = {}
    for k in keys:
        d0 = (k.get("ngay_tao") or "")[:10]
        if d0: days[d0] = days.get(d0, 0) + 1
    return out({"ok": True, "ctv": _ctv_public(cur), "keys": keys, "don_hang": ords,
                "nhat_ky": log, "khach_hang": _customers("ctv:" + u), "dong_thoi_gian": _key_events("ctv:" + u, 150), "key_theo_ngay": sorted(days.items())[-14:],
                "cong_no": _ctv_debt_info(cur), "thanh_toan": list(reversed(cur.get("payments", [])))[:20],
                "don_no": [{"id": o["id"], "khach": o.get("khach"), "con_no_k": r, "ngay": o.get("ngay_tao"), "bill": o.get("bill", "")} for o, r in _ctv_outstanding(u)]})

# ── CTV · đăng nhập + API ──
@app.post("/ctv/login")
def ctv_login():
    ip = (request.headers.get("X-Forwarded-For", "").split(",")[0].strip() or request.remote_addr or "0.0.0.0")
    if not _ratelimit(ip):
        return out({"ok": False, "thong_bao": "Thử quá nhiều lần, chờ 10 phút"}, 429)
    d = request.get_json(silent=True) or request.form
    u = str(d.get("username", "")).strip().lower()
    c = (STORE.get("ctvs") or {}).get(u)
    if not c or not _check_pw(str(d.get("password") or ""), c.get("password_hash")):
        _record_fail(ip)
        return out({"ok": False, "thong_bao": "Sai tài khoản hoặc mật khẩu CTV"}, 401)
    if c.get("status") != "active":
        return out({"ok": False, "thong_bao": "Tài khoản CTV đang bị khóa — liên hệ admin"}, 403)
    session["ctv"] = u
    _ctv_log(u, "login")
    return out({"ok": True, "thong_bao": "Xin chào " + (c.get("name") or u)})

@app.get("/ctv/logout")
def ctv_logout():
    u = session.get("ctv")
    if u: _ctv_log(u, "logout")
    session.pop("ctv", None)
    return redirect("/ctv")

@app.get("/ctv/api/overview")
def ctv_overview():
    c, g = ctv_guard()
    if g: return g
    u = c["username"]
    allowed = c.get("allowed_packages") or []
    today = datetime.now(VN).strftime("%Y-%m-%d")
    made_today = sum(1 for k in STORE["keys"].values()
                     if k.get("by") == "ctv:" + u and (k.get("created_at") or "")[:10] == today)
    pub = _ctv_public(c)
    return out({"ok": True, "ten": c.get("name") or u, "prefix": c.get("key_prefix") or "", "cong_no": _ctv_debt_info(c),
                "quyen": dict(DEFAULT_CTV_PERMS, **(c.get("perms") or {})),
                "hom_nay_da_tao": made_today, "cap_key_ngay": _to_int(c.get("max_keys_per_day")),
                "tong_key": pub["so_key"], "da_kich_hoat": pub["da_kich_hoat"],
                "dang_hoat_dong": pub["dang_hoat_dong"], "het_han": pub["het_han"],
                "doanh_thu_gan_key": pub["doanh_thu_gan_key"],
                "goi_duoc_ban": [{**p, "thoi_han": _dur_text(_pkg_sec(p))}
                                 for pid, p in STORE["packages"].items()
                                 if not allowed or pid in allowed]})

@app.post("/ctv/api/keys")
def ctv_create_key():
    c, g = ctv_guard()
    if g: return g
    d = request.get_json(silent=True) or request.form
    perms = dict(DEFAULT_CTV_PERMS, **(c.get("perms") or {}))
    if not perms.get("create_key"):
        return out({"ok": False, "thong_bao": "Bạn không có quyền tạo key — liên hệ admin"}, 403)
    # TÊN KHÁCH HÀNG BẮT BUỘC
    name = str(d.get("name", "")).strip()
    if len(name) < 2:
        return out({"ok": False, "thong_bao": "⚠️ BẮT BUỘC nhập TÊN KHÁCH HÀNG (tối thiểu 2 ký tự) trước khi tạo key"}, 400)
    pid = str(d.get("package_id", "")).strip().upper()
    pk = STORE["packages"].get(pid)
    if not pk: return out({"ok": False, "thong_bao": "Gói không tồn tại"}, 404)
    allowed = c.get("allowed_packages") or []
    if allowed and pid not in allowed:
        return out({"ok": False, "thong_bao": "Bạn chưa được cấp gói này — liên hệ admin"}, 403)
    # CTV chỉ tạo theo gói được cấp, không tự ngày/giờ/vĩnh viễn
    if d.get("permanent") or str(d.get("days", "")).strip() or str(d.get("hours", "")).strip():
        return out({"ok": False, "thong_bao": "CTV chỉ tạo key theo gói đã được cấp"}, 403)
    price = str(d.get("price", "")).strip()
    if price and not perms.get("custom_price"):
        return out({"ok": False, "thong_bao": "Bạn không có quyền tự nhập giá — sẽ tính theo giá gói"}, 403)
    # CÔNG NỢ: tạo trước – thu tiền 20:00–22:00 cuối ngày
    inf = _ctv_debt_info(c)
    if inf["khoa_tao_key"]:
        return out({"ok": False, "thong_bao": "⛔ " + inf["ly_do"], "cong_no": inf}, 403)
    unit_k = _money_k(pk.get("wholesale"))
    if unit_k <= 0:
        return out({"ok": False, "thong_bao": "Gói này chưa có giá nhập — liên hệ admin"}, 403)
    cost_k = unit_k * max(1, min(200, _to_int(d.get("count", 1), 1)))
    if inf["no_k"] + cost_k > inf["han_muc_k"]:
        return out({"ok": False, "thong_bao": "⚠️ Vượt hạn mức nợ %dK (đang nợ %dK, đơn này %dK) — thanh toán cho admin để tiếp tục" % (inf["han_muc_k"], inf["no_k"], cost_k), "cong_no": inf}, 403)
    # Hạn mức key/ngày
    cap = _to_int(c.get("max_keys_per_day"))
    cnt = max(1, min(200, _to_int(d.get("count", 1), 1)))
    if cap > 0:
        today = datetime.now(VN).strftime("%Y-%m-%d")
        made_today = sum(1 for k in STORE["keys"].values()
                         if k.get("by") == "ctv:" + c["username"] and (k.get("created_at") or "")[:10] == today)
        if made_today + cnt > cap:
            return out({"ok": False, "thong_bao": "⚠️ Hạn mức %d key/ngày — hôm nay đã tạo %d" % (cap, made_today)}, 403)
    d = dict(d)
    d["count"] = cnt; d["name"] = name; d["package_id"] = pid
    d.pop("days", None); d.pop("hours", None); d.pop("permanent", None)
    d.setdefault("prefix", c.get("key_prefix") or "")
    r, st = create_keys_batch(d, "ctv:" + c["username"])
    if r.get("ok"):
        o_ = STORE["orders"].get(r["don_hang"])
        if o_: o_["cost_k"] = cost_k; o_["unit_k"] = unit_k; o_["bill"] = ""; o_["bill_ok"] = False
        save_store()
        _ctv_log(c["username"], "create_key", "%d key · gói %s · KH %s · nhập %dK" % (r["da_tao"], pid, name, cost_k))
        r["cong_no"] = _ctv_debt_info(c); r["gia_nhap_k"] = cost_k
    return out(r, st)

@app.get("/ctv/api/orders")
def ctv_orders():
    c, g = ctv_guard()
    if g: return g
    L = sorted((o for o in STORE["orders"].values() if o.get("by") == "ctv:" + c["username"]), key=lambda o: o.get("ngay_tao", ""), reverse=True)[:80]
    return out({"ok": True, "cong_no": _ctv_debt_info(c), "don_hang": [
        {"id": o["id"], "khach": o.get("khach"), "goi": o.get("package"), "so_key": o.get("so_key"), "gia": o.get("price"),
         "gia_nhap_k": o.get("cost_k", 0), "ngay_tao": o.get("ngay_tao"), "bill": o.get("bill", ""), "bill_ok": bool(o.get("bill_ok")),
         "keys": o.get("keys", [])} for o in L]})

@app.post("/ctv/api/orders/<oid>/bill")
def ctv_order_bill(oid):
    c, g = ctv_guard()
    if g: return g
    o = STORE["orders"].get(oid)
    if not o or o.get("by") != "ctv:" + c["username"]:
        return out({"ok": False, "thong_bao": "Đơn này không phải của bạn"}, 403)
    if o.get("bill_ok"): return out({"ok": False, "thong_bao": "Bill đã được admin duyệt, không sửa được"}, 400)
    d = request.get_json(silent=True) or request.form
    b = str(d.get("bill", "")).strip()
    if len(b) < 4: return out({"ok": False, "thong_bao": "Nhập mã giao dịch / link ảnh bill của khách (tối thiểu 4 ký tự)"}, 400)
    o["bill"] = b[:300]; o["bill_at"] = now_iso()
    _ctv_log(c["username"], "bill", oid); save_store()
    return out({"ok": True, "thong_bao": "Đã gửi bill — chờ admin duyệt"})

@app.get("/ctv/api/keys")
def ctv_keys():
    c, g = ctv_guard()
    if g: return g
    u = c["username"]
    ks = [_key_public(k) for k in sorted((k for k in STORE["keys"].values() if k.get("by") == "ctv:" + u),
          key=lambda x: x.get("created_at", ""), reverse=True)]
    if not dict(DEFAULT_CTV_PERMS, **(c.get("perms") or {})).get("see_calls"):
        for k in ks: k.pop("luot_goi_hu", None); k.pop("luot_goi_md5", None)
    return out({"ok": True, "tong": len(ks), "keys": ks})

@app.get("/ctv/api/keys/<kid>/msg")
def ctv_key_msg(kid):
    c, g = ctv_guard()
    if g: return g
    for k in STORE["keys"].values():
        if k.get("key") == kid or k.get("id") == kid:
            if k.get("by") != "ctv:" + c["username"]:
                return out({"ok": False, "thong_bao": "Key này không do bạn tạo"}, 403)
            return out({"ok": True, "tin_nhan": _payment_msg(k)})
    return out({"ok": False, "thong_bao": "Không tìm thấy key"}, 404)

@app.post("/ctv/api/keys/<kid>")
def ctv_key_act(kid):
    c, g = ctv_guard()
    if g: return g
    d = request.get_json(silent=True) or request.form
    perms = dict(DEFAULT_CTV_PERMS, **(c.get("perms") or {}))
    if c.get("debt_lock"):
        return out({"ok": False, "thong_bao": "⛔ " + _ctv_debt_info(c)["ly_do"]}, 403)
    for k in STORE["keys"].values():
        if k.get("key") == kid or k.get("id") == kid:
            if k.get("by") != "ctv:" + c["username"]:
                return out({"ok": False, "thong_bao": "Key này không do bạn tạo"}, 403)
            if d.get("status") in ("banned", "active"):
                if not perms.get("lock_key"):
                    return out({"ok": False, "thong_bao": "Bạn không có quyền khóa/mở key"}, 403)
                k["status"] = d["status"]
                _ctv_log(c["username"], "lock_key" if d["status"] == "banned" else "unlock_key", kid)
            _ext = _to_int(d.get("extend_days")) * 86400 + _to_int(d.get("extend_hours")) * 3600
            if _ext:
                if not perms.get("extend_key"):
                    return out({"ok": False, "thong_bao": "Bạn không có quyền cộng thời hạn"}, 403)
                if k.get("activated") and k.get("expires_ts"):
                    k["expires_ts"] = max(k["expires_ts"], time.time()) + _ext
                    k["expires_at"] = datetime.fromtimestamp(k["expires_ts"], VN).replace(microsecond=0).isoformat()
                    k["duration_sec"] = (_key_dur_sec(k) or 0) + _ext
                elif not k.get("activated") and _key_dur_sec(k):
                    k["duration_sec"] = _key_dur_sec(k) + _ext
                k["duration_days"] = (k.get("duration_sec") // 86400 or None) if k.get("duration_sec") else k.get("duration_days")
                _ctv_log(c["username"], "extend_key", "%s +%s" % (kid, _dur_text(_ext)))
            save_store()
            return out({"ok": True, "key": _key_public(k), "tin_nhan_thanh_toan": _payment_msg(k)})
    return out({"ok": False, "thong_bao": "Không tìm thấy key"}, 404)
# ═══════════════════════════════════════════════════════════════════════════════
#  v10 · KHÁCH HÀNG · LỊCH SỬ KEY · INSIGHTS · CHU KỲ
# ═══════════════════════════════════════════════════════════════════════════════
def _ts(iso):
    try: return datetime.fromisoformat(str(iso)).timestamp()
    except Exception: return 0.0

def _customers(owner=None, q=""):
    """Gom key theo (người bán, tên khách) → hồ sơ khách: chi tiêu, thiết bị, lượt gọi, nhãn chăm sóc."""
    q = (q or "").strip().lower(); now = time.time(); groups = {}
    for k in STORE["keys"].values():
        if k.get("role") == "admin": continue
        by = k.get("by") or "admin"
        if owner and by != owner: continue
        nm = " ".join(str(k.get("name") or "").split()) or "(không tên)"
        groups.setdefault(by + "|" + nm.lower(), {"khach": nm, "owner": by, "ks": []})["ks"].append(k)
    res = []
    for g in groups.values():
        ks = g["ks"]; sts = [key_status(k) for k in ks]; devs, seen = [], set()
        for k in ks:
            for d in (k.get("devices") or {}).values():
                sg = d.get("device_id") or d.get("ua") or id(d)
                if sg in seen: continue
                seen.add(sg)
                devs.append({"ten": d.get("name", "Thiết bị"), "mo_ta": str(d.get("ua", ""))[:120],
                             "kich_hoat": d.get("activated_at"), "lan_cuoi_goi": d.get("last_call"),
                             "luot_goi": int(d.get("calls_hu", 0)) + int(d.get("calls_md5", 0)) + int(d.get("calls_sunwin", 0)), "key": k["key"]})
        last_call = max((k.get("last_call") or "" for k in ks), default="")
        exp = [k["expires_ts"] for k, s in zip(ks, sts) if s == "hoạt động" and k.get("expires_ts")]
        spend = sum(_money_k(k.get("price")) for k in ks)
        st = ("hoạt động" if "hoạt động" in sts else "chưa kích hoạt" if "chưa kích hoạt" in sts
              else "hết hạn" if "hết hạn" in sts else "khóa")
        tags = []
        if exp and min(exp) - now < 86400: tags.append("sắp hết hạn")
        if st == "hoạt động" and (not last_call or now - _ts(last_call) > 3 * 86400): tags.append("ngủ đông")
        if len(ks) >= 3 or spend >= 500: tags.append("VIP")
        if len(ks) >= 2: tags.append("khách quay lại")
        if st == "hết hạn": tags.append("cần chăm sóc")
        acts = [last_call] + [k.get("created_at") or "" for k in ks] + [k.get("activated_at") or "" for k in ks]
        row = {"khach": g["khach"], "owner": g["owner"], "trang_thai": st, "nhan": tags,
               "so_key": len(ks), "dang_chay": sts.count("hoạt động"), "da_kich_hoat": sum(1 for k in ks if k.get("activated")),
               "chi_tieu_k": spend, "lan_dau": min((k.get("created_at") or "" for k in ks), default=""),
               "hoat_dong_cuoi": max(acts), "goi_api_cuoi": last_call or None,
               "het_han_som": datetime.fromtimestamp(min(exp), VN).replace(microsecond=0).isoformat() if exp else None,
               "luot_goi": sum(int(k.get("calls_hu", 0)) + int(k.get("calls_md5", 0)) + int(k.get("calls_sunwin", 0)) for k in ks),
               "thiet_bi": devs, "keys": [_key_public(k) for k in sorted(ks, key=lambda x: x.get("created_at", ""), reverse=True)]}
        hay = (g["khach"] + " " + g["owner"] + " " + " ".join(k["key"] for k in ks) + " " + " ".join(d["mo_ta"] for d in devs)).lower()
        if q and q not in hay: continue
        res.append(row)
    res.sort(key=lambda r: r["hoat_dong_cuoi"], reverse=True)
    return res

def _key_events(owner=None, limit=200, q="", loai=""):
    """Dòng thời gian: tạo key · kích hoạt · gọi API · hết hạn · hành động CTV."""
    ev = []; now = time.time(); q = (q or "").strip().lower()
    for k in STORE["keys"].values():
        if k.get("role") == "admin": continue
        by = k.get("by") or "admin"
        if owner and by != owner: continue
        pk = STORE["packages"].get(k.get("package_id") or "", {})
        base = {"key": k["key"], "khach": k.get("name") or "", "by": by,
                "goi": k.get("package_name") or pk.get("name", ""), "gia": k.get("price", "")}
        ev.append(dict(base, at=k.get("created_at") or "", loai="tao_key", mo_ta="Tạo key" + (" · đơn " + k["order_id"] if k.get("order_id") else "")))
        if k.get("activated_at"):
            dv = ", ".join(d.get("name", "TB") for d in (k.get("devices") or {}).values())
            ev.append(dict(base, at=k["activated_at"], loai="kich_hoat", mo_ta="Khách kích hoạt" + (" · " + dv if dv else "")))
        if k.get("last_call"):
            ev.append(dict(base, at=k["last_call"], loai="goi_api", mo_ta="Gọi API gần nhất · Hũ %s · MD5 %s · Sunwin %s" % (k.get("calls_hu", 0), k.get("calls_md5", 0), k.get("calls_sunwin", 0))))
        if k.get("expires_ts") and now > k["expires_ts"]:
            ev.append(dict(base, at=k.get("expires_at") or "", loai="het_han", mo_ta="Key hết hạn"))
    for L in STORE.get("ctvlog", []):
        if L.get("action") == "create_key": 
            if not owner or ("ctv:" + str(L.get("ctv"))) == owner:
                ev.append({"at": L.get("at", ""), "loai": "ctv_create_key", "by": "ctv:" + str(L.get("ctv")), "khach": "", "key": "", "goi": "", "gia": "",
                           "mo_ta": "CTV tạo key · " + str(L.get("detail", ""))})
            continue
        if owner and ("ctv:" + str(L.get("ctv"))) != owner: continue
        ev.append({"at": L.get("at", ""), "loai": "ctv_" + str(L.get("action")), "by": "ctv:" + str(L.get("ctv")), "khach": "", "key": "", "goi": "", "gia": "",
                   "mo_ta": str(L.get("action")) + ((" · " + str(L["detail"])) if L.get("detail") else "")})
    if loai: ev = [e for e in ev if e["loai"] == loai or (loai == "ctv" and e["loai"].startswith("ctv_"))]
    if q: ev = [e for e in ev if q in (e["khach"] + " " + e["key"] + " " + e["by"] + " " + e["mo_ta"]).lower()]
    # tạo key ở admin/ctv đã có sự kiện riêng → bỏ trùng log "ctv_create_key" khi đang lọc đúng loại tao_key
    ev.sort(key=lambda e: e["at"], reverse=True)
    return ev[:limit]

@app.get("/admin/api/customers")
def adm_customers():
    g = guard()
    if g: return g
    by = request.args.get("by", ""); lst = _customers(by or None, request.args.get("q", ""))
    return out({"ok": True, "tong": len(lst), "khach": lst,
                "chu": sorted({r["owner"] for r in lst})})

@app.get("/admin/api/keylog")
def adm_keylog():
    g = guard()
    if g: return g
    by = request.args.get("by", "") or None
    lim = max(20, min(1000, _to_int(request.args.get("limit", 300), 300)))
    ev = _key_events(by, lim, request.args.get("q", ""), request.args.get("loai", ""))
    base = datetime.now(VN).date(); cnt = defaultdict(int); act = defaultdict(int); hours = [0] * 24
    for k in STORE["keys"].values():
        if k.get("role") == "admin" or (by and (k.get("by") or "admin") != by): continue
        cnt[(k.get("created_at") or "")[:10]] += 1; act[(k.get("activated_at") or "")[:10]] += 1
        try: hours[int((k.get("created_at") or "")[11:13])] += 1
        except Exception: pass
    days = [(base - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(13, -1, -1)]
    owners = sorted({(k.get("by") or "admin") for k in STORE["keys"].values() if k.get("role") != "admin"})
    return out({"ok": True, "tong": len(ev), "su_kien": ev, "chu": owners,
                "theo_ngay": [[d[5:], cnt[d], act[d]] for d in days], "theo_gio": hours})

@app.get("/admin/api/insights")
def adm_insights():
    g = guard()
    if g: return g
    now = time.time(); today = datetime.now(VN).date()
    keys = [k for k in STORE["keys"].values() if k.get("role") != "admin"]
    rev, cnt, hours = defaultdict(int), defaultdict(int), [0] * 24
    for k in keys:
        d0 = (k.get("created_at") or "")[:10]; rev[d0] += _money_k(k.get("price")); cnt[d0] += 1
        try: hours[int((k.get("created_at") or "")[11:13])] += 1
        except Exception: pass
    days = [(today - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(13, -1, -1)]
    d14 = [[d[5:], rev[d], cnt[d]] for d in days]
    last7, prev7 = sum(x[1] for x in d14[-7:]), sum(x[1] for x in d14[:7])
    own = {}
    for k in keys:
        by = k.get("by") or "admin"
        o = own.setdefault(by, {"by": by, "ten": ((STORE.get("ctvs") or {}).get(by[4:], {}).get("name") if by.startswith("ctv:") else "Admin") or by,
                               "so_key": 0, "kich_hoat": 0, "doanh_thu_k": 0, "doanh_thu_7d_k": 0, "key_7d": 0})
        o["so_key"] += 1; o["kich_hoat"] += 1 if k.get("activated") else 0
        o["doanh_thu_k"] += _money_k(k.get("price"))
        if (k.get("created_at") or "")[:10] >= days[-7]:
            o["doanh_thu_7d_k"] += _money_k(k.get("price")); o["key_7d"] += 1
    top = sorted(own.values(), key=lambda o: (o["doanh_thu_7d_k"], o["doanh_thu_k"]), reverse=True)[:8]
    pk = {}
    for k in keys:
        nm = k.get("package_name") or STORE["packages"].get(k.get("package_id") or "", {}).get("name") or "Tuỳ chỉnh"
        p = pk.setdefault(nm, {"goi": nm, "so_key": 0, "doanh_thu_k": 0}); p["so_key"] += 1; p["doanh_thu_k"] += _money_k(k.get("price"))
    renew, dorm = [], []
    for k in keys:
        st = key_status(k); exp = k.get("expires_ts")
        base = {"key": k["key"], "khach": k.get("name") or "(không tên)", "by": k.get("by") or "admin", "trang_thai": st}
        if exp and ((st == "hoạt động" and 0 < exp - now < 72 * 3600) or (st == "hết hạn" and now - exp < 7 * 86400)):
            renew.append(dict(base, het_han=k.get("expires_at"), gio_con=round((exp - now) / 3600, 1)))
        if st == "hoạt động":
            lc = _ts(k.get("last_call")) if k.get("last_call") else 0
            ref = lc or _ts(k.get("activated_at"))
            if ref and now - ref > (3 if lc else 1) * 86400:
                dorm.append(dict(base, ngay_im=round((now - ref) / 86400, 1), tung_goi=bool(lc)))
    renew.sort(key=lambda r: r["gio_con"]); dorm.sort(key=lambda r: -r["ngay_im"])
    alerts = []
    for c in (STORE.get("ctvs") or {}).values():
        p = _ctv_public(c)
        if p.get("thu_hoi"): alerts.append({"muc": "bad", "text": "CTV %s đang bị THU HỒI key (nợ quá hạn)" % p["username"], "go": "ctv"})
        elif p.get("qua_han_k"): alerts.append({"muc": "warn", "text": "CTV %s nợ quá hạn %sK" % (p["username"], p["qua_han_k"]), "go": "ctv"})
        if p.get("cho_duyet"): alerts.append({"muc": "warn", "text": "CTV %s có phiếu thanh toán chờ duyệt" % p["username"], "go": "ctv"})
        if p.get("don_chua_bill"): alerts.append({"muc": "info", "text": "CTV %s còn %s đơn chưa gửi bill" % (p["username"], p["don_chua_bill"]), "go": "dh"})
    for c, t in TABLES.items():
        if t.err: alerts.append({"muc": "bad", "text": "Bàn %s lỗi nguồn: %s" % (t.name, str(t.err)[:80]), "go": c})
    if renew: alerts.append({"muc": "info", "text": "%d key sắp/vừa hết hạn — cơ hội gia hạn" % len(renew), "go": "ov"})
    if not (GIST_TOKEN and GIST_ID): alerts.append({"muc": "warn", "text": "Chưa bật backup Gist — redeploy Render sẽ mất key", "go": "ov"})
    act = sum(1 for k in keys if k.get("activated"))
    return out({"ok": True, "doanh_thu_14": d14, "doanh_thu_7d_k": last7, "doanh_thu_7d_truoc_k": prev7,
                "doanh_thu_hom_nay_k": rev[days[-1]], "key_hom_nay": cnt[days[-1]],
                "ty_le_kich_hoat": round(act / len(keys) * 100, 1) if keys else 0,
                "top_chu": top, "theo_goi": sorted(pk.values(), key=lambda p: -p["doanh_thu_k"]),
                "theo_gio": hours, "gia_han": renew[:40], "ngu_dong": dorm[:25], "canh_bao": alerts})

@app.get("/ctv/login")
def ctv_login_page(): return redirect("/ctv")

# ═══════════════════════════════════════════════════════════════════════════════
#  ADMIN UI v13 — STUDIO: 2 loại key (LC79 2 bàn / Sunwin 1 bàn) · topbar + rail · palette · lịch sử 3 bàn
# ═══════════════════════════════════════════════════════════════════════════════
ADMIN_HTML = r"""<!doctype html><html lang="vi" data-theme="light"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#ffffff">
<title>PAW TX · Quản trị</title>
<style>
:root{--r:16px;--r-sm:10px;--mono:'SF Mono',ui-monospace,Menlo,Consolas,monospace;--ease:cubic-bezier(.22,.61,.36,1)}
[data-theme=dark]{--bg:#070b12;--s1:#0c111a;--s2:#121926;--s3:#1a2334;--line:#212b3d;--line2:#2c3a53;--tx:#ecf1fa;--tx2:#96a3bf;--tx3:#5d6a89;--acc:#2bd6b0;--acc2:#5b8cf7;--accSoft:rgba(43,214,176,.11);--grad:linear-gradient(135deg,#2bd6b0,#4f8ff7);--ok:#2fd9a3;--okSoft:rgba(47,217,163,.12);--bad:#fb7483;--badSoft:rgba(251,116,131,.12);--warn:#f3c15e;--warnSoft:rgba(243,193,94,.12);--tai:#ff5d77;--taiSoft:rgba(255,93,119,.13);--xiu:#3ebdf7;--xiuSoft:rgba(62,189,247,.13);--sw:#ff9f5f;--swSoft:rgba(255,159,95,.13);--sh:0 14px 34px rgba(0,0,0,.34);color-scheme:dark}
[data-theme=light]{--bg:#ffffff;--s1:#ffffff;--s2:#f5f7fc;--s3:#ecf0f9;--line:#e1e6f2;--line2:#cbd4e8;--tx:#111731;--tx2:#4f5a7c;--tx3:#8892b2;--acc:#0b9c86;--acc2:#3f55ea;--accSoft:rgba(11,156,134,.09);--grad:linear-gradient(135deg,#0b9c86,#3f55ea);--ok:#0b9a68;--okSoft:rgba(11,154,104,.1);--bad:#d93b52;--badSoft:rgba(217,59,82,.08);--warn:#9a6800;--warnSoft:rgba(154,104,0,.09);--tai:#d93b52;--taiSoft:rgba(217,59,82,.09);--xiu:#077fb6;--xiuSoft:rgba(7,127,182,.09);--sw:#bf6611;--swSoft:rgba(191,102,17,.09);--sh:0 10px 26px rgba(20,30,60,.08);color-scheme:light}
*{box-sizing:border-box}
html{background:var(--bg);-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--tx);font:14px/1.55 Inter,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",sans-serif;min-height:100vh}
button{font:inherit;color:inherit;border:0;background:none;cursor:pointer;padding:0;text-align:left}
input,select,textarea{font:inherit;color:var(--tx);background:var(--s2);border:1.5px solid var(--line);border-radius:11px;padding:10px 12px;width:100%;outline:none;transition:border-color .15s,box-shadow .15s}
input:focus,select:focus,textarea:focus{border-color:var(--acc);box-shadow:0 0 0 3px var(--accSoft)}
input::placeholder,textarea::placeholder{color:var(--tx3)}
textarea{font-family:var(--mono);font-size:12.5px;line-height:1.62;resize:vertical}
select{appearance:none;background-image:linear-gradient(45deg,transparent 50%,var(--tx3) 50%),linear-gradient(135deg,var(--tx3) 50%,transparent 50%);background-position:calc(100% - 17px) 18px,calc(100% - 12px) 18px;background-size:5px 5px,5px 5px;background-repeat:no-repeat;padding-right:32px}
label{display:block;font-size:10.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--tx3);margin:14px 0 6px}
h1,h2,h3{margin:0}
h1{font-size:19px;font-weight:900;letter-spacing:-.02em}
h2{font-size:14px;font-weight:800;letter-spacing:-.01em}
h3{font-size:12.5px;font-weight:800}
p{margin:0 0 8px}
a{color:var(--acc);text-decoration:none}
.ic{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.85;stroke-linecap:round;stroke-linejoin:round;flex:0 0 auto;vertical-align:-3px;display:inline-block}
.ic.xs{width:13px;height:13px;vertical-align:-2px}
.ic.sm{width:15px;height:15px;vertical-align:-2px}
.ic.lg{width:22px;height:22px}
.ic.xl{width:26px;height:26px}
.muted{color:var(--tx3);font-size:12.5px}
.dim{color:var(--tx2)}
.mono{font-family:var(--mono)}
.hide{display:none!important}
.nowrap{white-space:nowrap}
.sp{flex:1;min-width:0}
.tr{text-align:right}
.mt6{margin-top:6px}.mt10{margin-top:10px}.mt14{margin-top:14px}
/* ── shell ───────────────────────────────────────────── */
.shell{display:grid;grid-template-columns:256px minmax(0,1fr);min-height:100vh}
.rail{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;padding:16px 12px 12px;border-right:1px solid var(--line);background:var(--s1);overflow:auto}
.brand{display:flex;align-items:center;gap:11px;padding:2px 8px 14px;margin-bottom:4px}
.brand .mark{width:40px;height:40px;border-radius:13px;background:var(--grad);color:#fff;display:grid;place-items:center;box-shadow:0 8px 20px rgba(43,214,176,.26)}
.brand b{display:block;font-size:15px;line-height:1.15;letter-spacing:-.02em}
.brand small{font-size:9.5px;letter-spacing:.17em;font-weight:800;color:var(--tx3)}
.grp{font-size:9.5px;font-weight:800;letter-spacing:.15em;color:var(--tx3);padding:15px 12px 6px}
.navi{display:flex;align-items:center;gap:10px;width:100%;padding:9px 11px;border-radius:11px;color:var(--tx2);font-weight:700;font-size:13px;position:relative;transition:background .13s,color .13s}
.navi:hover{background:var(--s2);color:var(--tx)}
.navi.on{background:var(--accSoft);color:var(--acc)}
.navi.on::before{content:'';position:absolute;left:-12px;top:9px;bottom:9px;width:3px;border-radius:9px;background:var(--grad)}
.navi .ic{opacity:.85}
.navi.on .ic{opacity:1}
.navi .bdg{margin-left:auto;font-size:10.5px;font-weight:900;padding:1px 7px;border-radius:99px;background:var(--badSoft);color:var(--bad)}
.rail .grow{flex:1}
.railfoot{border-top:1px solid var(--line);margin-top:10px;padding-top:8px}
.main{min-width:0;display:flex;flex-direction:column}
.topbar{position:sticky;top:0;z-index:40;display:flex;align-items:center;gap:10px;padding:11px clamp(14px,2.6vw,28px);border-bottom:1px solid var(--line);background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(14px)}
.topbar .ttl{min-width:0}
.topbar .ttl small{display:block;font-size:11.5px;color:var(--tx3);font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.topbar .chipg{font-size:9.5px;font-weight:800;letter-spacing:.11em;color:var(--tx3);border:1px solid var(--line);border-radius:99px;padding:3px 9px;white-space:nowrap}
.tbtn{width:36px;height:36px;border-radius:10px;background:var(--s2);border:1px solid var(--line);display:grid;place-items:center;color:var(--tx2);flex-shrink:0;transition:border-color .13s,color .13s}
.tbtn:hover{border-color:var(--line2);color:var(--tx)}
.searchbtn{display:flex;align-items:center;gap:7px;padding:8px 11px;border-radius:11px;background:var(--s2);border:1px solid var(--line);color:var(--tx3);font-size:12px;font-weight:700}
.searchbtn kbd{font:10px var(--mono);background:var(--s3);border:1px solid var(--line);border-radius:5px;padding:1px 5px;color:var(--tx2)}
.livepill{display:none;align-items:center;gap:6px;padding:6px 10px;border-radius:99px;background:var(--okSoft);color:var(--ok);font-size:11px;font-weight:800}
.livepill.on{display:inline-flex}
.livepill i{width:6px;height:6px;border-radius:50%;background:currentColor;animation:pulse 2s infinite}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(.8)}}
.work{padding:18px clamp(14px,2.6vw,28px) 110px;width:100%;max-width:1340px;margin:0 auto}
/* ── cards ───────────────────────────────────────────── */
.card{background:var(--s1);border:1px solid var(--line);border-radius:var(--r);padding:16px;margin-bottom:14px}
.card.tight{padding:12px}
.card-h{display:flex;align-items:center;gap:9px;flex-wrap:wrap;margin-bottom:12px}
.card-h h2{flex:0 1 auto}
.card-h .sp{flex:1}
.card-h .hi{width:28px;height:28px;border-radius:9px;background:var(--accSoft);color:var(--acc);display:grid;place-items:center;flex:0 0 auto}
.grid{display:grid;gap:14px}
.g2{grid-template-columns:repeat(auto-fit,minmax(320px,1fr))}
.g3{grid-template-columns:repeat(auto-fit,minmax(236px,1fr))}
.g4{grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}
.split{display:grid;grid-template-columns:minmax(0,1fr) 372px;gap:14px;align-items:start}
@media(max-width:1080px){.split{grid-template-columns:1fr}}
.row{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.row3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
/* ── kpi / hero ──────────────────────────────────────── */
.kgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(168px,1fr));gap:12px;margin-bottom:14px}
.kpi{background:var(--s1);border:1px solid var(--line);border-radius:14px;padding:13px 14px;min-width:0;position:relative;overflow:hidden}
.kpi .kl{display:flex;align-items:center;gap:6px;font-size:10.5px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:var(--tx3);margin-bottom:6px}
.kpi b{display:block;font-size:23px;font-weight:900;letter-spacing:-.03em;line-height:1.15;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kpi small{display:block;font-size:11.5px;color:var(--tx3);margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kpi.ok b{color:var(--ok)}.kpi.wn b{color:var(--warn)}.kpi.bd b{color:var(--bad)}.kpi.bl b{color:var(--acc2)}.kpi.sw b{color:var(--sw)}
.hero{position:relative;overflow:hidden;background:var(--grad);border-radius:var(--r);color:#fff;padding:18px 20px;margin-bottom:14px;box-shadow:0 14px 30px rgba(43,214,176,.2)}
.hero .hrow{display:flex;gap:20px;align-items:center;flex-wrap:wrap;position:relative;z-index:1}
.hero .lbl{font-size:10.5px;font-weight:800;letter-spacing:.1em;opacity:.92}
.hero .hv{font-size:32px;font-weight:900;letter-spacing:-.035em;line-height:1.12}
.hero .bdg{display:inline-flex;align-items:center;gap:4px;font-size:12px;font-weight:800;background:rgba(0,0,0,.2);padding:3px 10px;border-radius:99px;margin-top:5px}
.spark{display:flex;align-items:flex-end;gap:3px;height:58px;flex:1;min-width:150px}
.spark i{flex:1;background:rgba(255,255,255,.4);border-radius:3px 3px 0 0;min-height:2px;transition:height .3s}
.spark i.hi{background:#fff}
/* ── buttons ─────────────────────────────────────────── */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;padding:9px 13px;border-radius:11px;background:var(--s3);border:1px solid var(--line);font-weight:800;font-size:13px;transition:filter .15s,transform .1s,border-color .15s;color:var(--tx)}
.btn:hover{filter:brightness(1.08);border-color:var(--line2)}
.btn:active{transform:scale(.975)}
.btn.pri{background:var(--grad);color:#fff;border-color:transparent;box-shadow:0 5px 14px rgba(43,214,176,.22)}
.btn.ok{background:var(--okSoft);color:var(--ok);border-color:transparent}
.btn.bad{background:var(--badSoft);color:var(--bad);border-color:transparent}
.btn.warn{background:var(--warnSoft);color:var(--warn);border-color:transparent}
.btn.ghost{background:transparent}
.btn.sm{padding:6px 10px;font-size:12px;border-radius:9px}
.btn.big{width:100%;padding:12px;font-size:14px}
.btn[disabled]{opacity:.5;pointer-events:none}
.btn.load{pointer-events:none;opacity:.75}
.btn.load::before{content:'';width:13px;height:13px;border:2px solid currentColor;border-top-color:transparent;border-radius:50%;animation:spin .7s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.btns{display:flex;gap:7px;flex-wrap:wrap;align-items:center}
/* ── segmented / chips ───────────────────────────────── */
.fgroup{display:flex;align-items:center;gap:9px;flex-wrap:wrap;margin-top:10px}
.flabel{font-size:10px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--tx3);min-width:66px}
.seg{display:flex;gap:3px;padding:3px;background:var(--s2);border:1px solid var(--line);border-radius:11px;flex-wrap:wrap}
.seg button{padding:6px 11px;border-radius:8px;font-size:12px;font-weight:800;color:var(--tx3);transition:background .12s,color .12s;white-space:nowrap}
.seg button:hover{color:var(--tx)}
.seg button.on{background:var(--s1);color:var(--acc);box-shadow:0 2px 8px rgba(0,0,0,.16)}
.pills{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.pill{padding:5px 11px;border-radius:99px;background:var(--s2);border:1px solid var(--line);font-size:11.5px;font-weight:800;color:var(--tx2)}
.pill.on{background:var(--accSoft);border-color:var(--acc);color:var(--acc)}
.tag{display:inline-flex;align-items:center;gap:4px;padding:2px 9px;border-radius:99px;font-size:11px;font-weight:800;background:var(--s3);color:var(--tx2);white-space:nowrap}
.tag.act{background:var(--okSoft);color:var(--ok)}
.tag.ban{background:var(--badSoft);color:var(--bad)}
.tag.exp{background:var(--warnSoft);color:var(--warn)}
.tag.idle{background:var(--accSoft);color:var(--acc)}
.tag.bl{background:rgba(91,140,247,.13);color:var(--acc2)}
.tag.tai{background:var(--taiSoft);color:var(--tai)}
.tag.xiu{background:var(--xiuSoft);color:var(--xiu)}
.tag.sw{background:var(--swSoft);color:var(--sw)}
.tag.lg{font-size:13px;padding:5px 13px}
/* ── options ─────────────────────────────────────────── */
.opts{display:grid;grid-template-columns:repeat(auto-fill,minmax(158px,1fr));gap:8px}
.opt{width:100%;padding:11px 12px;border-radius:13px;background:var(--s2);border:1.5px solid var(--line);transition:border-color .13s,background .13s}
.opt b{display:flex;align-items:center;gap:6px;font-size:13px;font-weight:800}
.opt small{display:block;color:var(--tx3);font-size:11.5px;margin-top:2px}
.opt:hover{border-color:var(--line2)}
.opt.on{border-color:var(--acc);background:var(--accSoft);box-shadow:0 0 0 1px var(--acc)}
/* ── list rows ───────────────────────────────────────── */
.li{display:flex;gap:11px;align-items:flex-start;flex-wrap:wrap;padding:12px;border-radius:13px;background:var(--s2);border:1px solid var(--line);margin-bottom:8px;transition:border-color .13s}
.li:hover{border-color:var(--line2)}
.li.click{cursor:pointer}
.li-main{flex:1;min-width:170px}
.li-top{display:flex;gap:7px;align-items:center;flex-wrap:wrap}
.li-meta{display:flex;gap:12px;flex-wrap:wrap;font-size:11.5px;color:var(--tx3);margin-top:4px}
.li-meta b{color:var(--tx2)}
.k{font-family:var(--mono);font-weight:800;font-size:13px;letter-spacing:-.01em}
.ck{width:17px;height:17px;accent-color:var(--acc);flex-shrink:0;margin-top:3px}
.bulkbar{position:sticky;top:64px;z-index:30;display:flex;gap:7px;align-items:center;flex-wrap:wrap;padding:9px 11px;margin-bottom:10px;border-radius:13px;background:var(--s1);border:1px solid var(--acc);box-shadow:var(--sh)}
.evr{display:flex;gap:10px;padding:9px 0;border-top:1px solid var(--line);align-items:flex-start}
.evr:first-child{border-top:0}
.evr .ei{width:24px;height:24px;border-radius:8px;background:var(--s2);color:var(--tx2);display:grid;place-items:center;flex:0 0 auto}
.evr .b{font-size:12.5px;font-weight:700}
/* ── tables ──────────────────────────────────────────── */
.scrollx{overflow-x:auto;-webkit-overflow-scrolling:touch}
table{width:100%;border-collapse:collapse;font-size:12.5px}
th{font-size:10px;letter-spacing:.07em;text-transform:uppercase;color:var(--tx3);text-align:left;padding:8px;border-bottom:1px solid var(--line2);white-space:nowrap;font-weight:800}
td{padding:8px;border-bottom:1px solid var(--line);white-space:nowrap}
tbody tr:hover td{background:var(--s2)}
tbody tr:last-child td{border-bottom:0}
/* v16: tô màu riêng dòng WIN / LOSE trong bảng phiên */
tbody tr.r-win td{background:var(--okSoft)}
tbody tr.r-lose td{background:var(--badSoft)}
tbody tr.r-win td:first-child{box-shadow:inset 3px 0 0 var(--ok)}
tbody tr.r-lose td:first-child{box-shadow:inset 3px 0 0 var(--bad)}
.tag.wl-w{background:var(--okSoft);color:var(--ok);font-size:12px;padding:3px 11px}
.tag.wl-l{background:var(--badSoft);color:var(--bad);font-size:12px;padding:3px 11px}
/* ── charts ──────────────────────────────────────────── */
.bars{display:flex;align-items:flex-end;gap:5px;height:106px;padding-top:6px}
.bars>div{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:3px;height:100%;min-width:0}
.bars i{display:block;width:100%;border-radius:5px 5px 2px 2px;background:var(--grad);min-height:3px;transition:height .35s}
.bars span{font-size:9px;color:var(--tx3);white-space:nowrap}
.bars b{font-size:9.5px;color:var(--tx2);font-weight:700}
.heat{display:grid;grid-template-columns:repeat(24,1fr);gap:3px;align-items:end;height:58px}
.heat i{display:block;border-radius:3px 3px 1px 1px;background:var(--acc2);min-height:3px}
.hl{display:grid;grid-template-columns:repeat(24,1fr);gap:3px;font-size:8.5px;color:var(--tx3);text-align:center;margin-top:3px}
.ring{position:relative;width:84px;height:84px;border-radius:50%;display:grid;place-items:center;flex-shrink:0;background:conic-gradient(var(--rc,var(--ok)) calc(var(--pv)*1%),var(--s3) 0)}
.ring::after{content:'';position:absolute;inset:8px;border-radius:50%;background:var(--s1)}
.ring b{position:relative;z-index:1;font-size:18px;font-weight:900}
.dots{display:flex;gap:4px;flex-wrap:wrap}
.dots i{width:12px;height:12px;border-radius:3px;background:var(--s3)}
.dots i.w{background:var(--ok)}.dots i.l{background:var(--bad)}.dots i.s{background:var(--line2)}
.pgb{height:6px;border-radius:99px;background:var(--s3);overflow:hidden}
.pgb i{display:block;height:100%;border-radius:99px;background:var(--grad)}
/* ── misc ────────────────────────────────────────────── */
.msg{white-space:pre-wrap;word-break:break-word;background:var(--s2);border:1px dashed var(--line2);border-radius:12px;padding:12px;font-size:13px;line-height:1.62}
.alert{display:flex;gap:9px;align-items:center;width:100%;padding:9px 11px;border-radius:11px;margin-bottom:6px;background:var(--s2);border:1px solid var(--line);font-size:12.5px;font-weight:600;transition:border-color .13s}
.alert:hover{border-color:var(--line2)}
.alert.bad{border-color:var(--bad);background:var(--badSoft)}
.alert.warn{border-color:var(--warn);background:var(--warnSoft)}
.alert .ai{color:var(--tx2);display:grid;place-items:center}
.alert.bad .ai{color:var(--bad)}.alert.warn .ai{color:var(--warn)}
.note{display:flex;gap:9px;align-items:flex-start;padding:10px 12px;border-radius:11px;background:var(--s2);border:1px solid var(--line);font-size:12.5px;color:var(--tx2);line-height:1.6}
.note .ic{margin-top:2px;color:var(--acc)}
.note.warn{border-color:var(--warn);background:var(--warnSoft);color:var(--warn)}
.note.bad{border-color:var(--bad);background:var(--badSoft);color:var(--bad)}
.note.warn .ic,.note.bad .ic{color:inherit}
.dl{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;font-size:12.5px}
.dl dt{color:var(--tx3);font-weight:700}
.dl dd{margin:0;text-align:right;font-weight:700}
.aside-sticky{position:sticky;top:72px}
/* ── modal ───────────────────────────────────────────── */
.mbg{position:fixed;inset:0;z-index:90;background:rgba(0,0,0,.64);backdrop-filter:blur(4px);display:flex;align-items:flex-end;justify-content:center;padding:0}
.modal{background:var(--s1);border:1px solid var(--line);border-radius:20px 20px 0 0;padding:16px;width:100%;max-width:580px;max-height:92vh;overflow:auto;animation:up .2s var(--ease)}
@media(min-width:760px){.mbg{align-items:center;padding:20px}.modal{border-radius:20px}.modal.xm{max-width:880px}}
@keyframes up{from{transform:translateY(14px);opacity:.4}to{transform:none;opacity:1}}
.mh{display:flex;align-items:center;gap:9px;margin-bottom:6px}
.mh h2{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#toast{position:fixed;left:50%;top:14px;transform:translateX(-50%);z-index:130;background:var(--tx);color:var(--bg);padding:9px 16px;border-radius:99px;font-weight:800;font-size:12.5px;display:none;box-shadow:0 12px 30px rgba(0,0,0,.42);max-width:88vw;text-align:center}
#pbar{position:fixed;top:0;left:0;height:3px;width:0;z-index:200;background:var(--grad);opacity:0;transition:width .3s,opacity .3s;pointer-events:none}
.skel{height:70px;border-radius:14px;margin-bottom:10px;background:linear-gradient(90deg,var(--s2),var(--s3),var(--s2));background-size:200% 100%;animation:sh 1.2s infinite}
@keyframes sh{to{background-position:-200% 0}}
/* ── login ───────────────────────────────────────────── */
.loginwrap{min-height:100vh;display:grid;place-items:center;padding:22px}
.lgbox{width:100%;max-width:370px}
.lgbox .mark{width:58px;height:58px;border-radius:18px;background:var(--grad);color:#fff;display:grid;place-items:center;margin:0 auto 16px;box-shadow:0 12px 30px rgba(43,214,176,.28)}
.pw{position:relative}
.pw input{padding-right:44px}
.pw .eye{position:absolute;right:6px;top:5px;width:32px;height:32px;display:grid;place-items:center;color:var(--tx3);border-radius:8px}
.pw .eye:hover{color:var(--tx)}
/* ── bottom bar ──────────────────────────────────────── */
.tabbar{display:none}
@media(max-width:960px){
 .shell{display:block}
 .rail{display:none}
 .tabbar{display:grid;grid-template-columns:repeat(5,1fr);position:fixed;left:0;right:0;bottom:0;z-index:50;background:color-mix(in srgb,var(--s1) 96%,transparent);backdrop-filter:blur(14px);border-top:1px solid var(--line);padding:5px 5px max(6px,env(safe-area-inset-bottom))}
 .tabbar button{display:flex;flex-direction:column;align-items:center;gap:3px;padding:6px 2px;border-radius:10px;font-size:10px;font-weight:800;color:var(--tx3)}
 .tabbar button.on{color:var(--acc);background:var(--accSoft)}
 .searchbtn kbd{display:none}
 .row,.row3{grid-template-columns:1fr}
 .work{padding-bottom:96px}
 .topbar{padding:10px 14px}
 .topbar .chipg{display:none}
 .kpi b{font-size:20px}
 .hero .hv{font-size:27px}
}
@media(max-width:560px){
 .kgrid{grid-template-columns:repeat(2,1fr)}
 .hero{padding:15px 16px}.hero .hv{font-size:23px}
 .card{padding:12px;border-radius:14px}
 .work{padding:10px 10px 96px;max-width:100%}
 table{font-size:11.5px}th,td{padding:7px 6px}
 .seg{width:100%}.seg button{flex:1;padding:6px 8px}
 .kpi b{font-size:19px}.kpi{padding:11px 12px}
 .li{padding:10px}.btn{padding:9px 11px;font-size:12.5px}
}
::-webkit-scrollbar{width:8px;height:8px}::-webkit-scrollbar-thumb{background:var(--line);border-radius:8px}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
.bhero{display:grid;grid-template-columns:auto minmax(0,1fr);gap:18px;align-items:center}
.bhero .stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.bmini{background:var(--s2);border:1px solid var(--line);border-radius:12px;padding:9px 11px}
.bmini small{display:block;font-size:10.5px;font-weight:800;letter-spacing:.06em;color:var(--tx3);text-transform:uppercase}
.bmini b{font-size:19px;font-weight:900}
.base{position:relative;height:8px;border-radius:99px;background:var(--s3);overflow:visible}
.base i{display:block;height:100%;border-radius:99px;background:var(--grad)}
.base u{position:absolute;left:50%;top:-3px;bottom:-3px;width:2px;background:var(--tx3);text-decoration:none}
.bpred{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:14px}
.bside{border-radius:16px;padding:16px;display:flex;align-items:center;gap:14px;min-width:0}
.bside.tai{background:var(--taiSoft);border:1.5px solid var(--tai)}
.bside.xiu{background:var(--xiuSoft);border:1.5px solid var(--xiu)}
.bside.wait{background:var(--s2);border:1.5px dashed var(--line2)}
.bside .big{font-size:34px;font-weight:900;line-height:1.05;letter-spacing:-.02em}
.seg{display:inline-flex;background:var(--s2);border:1px solid var(--line);border-radius:11px;padding:3px;gap:2px}
.seg button{padding:6px 12px;border-radius:8px;font-size:12px;font-weight:800;color:var(--tx2)}
.seg button.on{background:var(--s1);color:var(--tx);box-shadow:0 1px 4px rgba(20,30,60,.16)}
/* v34 — LỊCH SỬ DỰ ĐOÁN: hiện đủ 50 phiên, KHÔNG khung kéo (cuộn theo trang) */
.hist2 .card-h{margin-bottom:12px}
.hbhead{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin:2px 0 8px}
.hbhead small{font-size:10.5px;font-weight:800;letter-spacing:.08em;color:var(--tx3);text-transform:uppercase}
.hleg{display:flex;gap:12px;font-size:11.5px;color:var(--tx2);font-weight:700}
.hleg i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px;background:var(--s3)}
.hleg i.w{background:var(--ok)}.hleg i.l{background:var(--bad)}.hleg i.s{border:1.5px dashed var(--line2);background:transparent}
.hboard{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:6px;margin:0 0 18px}
.hc{aspect-ratio:5/3;border-radius:11px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;border:1.5px solid var(--line);background:var(--s2);font-weight:900;font-size:14px;line-height:1;color:var(--tx2);position:relative;transition:transform .12s var(--ease)}
.hc:hover{transform:translateY(-2px)}
.hc .ic{width:16px;height:16px;stroke-width:3.2}
.hc.w{background:var(--ok);border-color:var(--ok);color:#fff;box-shadow:0 3px 10px var(--okSoft)}
.hc.l{background:var(--bad);border-color:var(--bad);color:#fff;box-shadow:0 3px 10px var(--badSoft)}
.hc.w b,.hc.l b{color:#fff}
.hc.s{border-style:dashed;color:var(--tx3)}
.hc.e{background:transparent;border:1.5px dashed var(--line);opacity:.5}
.hc.nw{box-shadow:0 0 0 3px var(--accSoft),0 0 0 1.5px var(--acc)}
.hlist{display:flex;flex-direction:column;gap:8px}
.lsr{display:grid;grid-template-columns:96px minmax(0,1fr) 16px minmax(0,1.35fr) 96px;grid-template-areas:"id pr ar rs bd";align-items:center;gap:10px;padding:11px 14px 11px 18px;border-radius:14px;border:1px solid var(--line);background:var(--s1);position:relative;overflow:hidden;transition:transform .12s var(--ease),box-shadow .12s}
.lsr:hover{transform:translateX(2px);box-shadow:var(--sh)}
.lsr:before{content:"";position:absolute;left:0;top:0;bottom:0;width:6px;background:var(--line2)}
.lsr.win{background:linear-gradient(90deg,var(--okSoft),transparent 62%),var(--s1)}.lsr.win:before{background:var(--ok)}
.lsr.lose{background:linear-gradient(90deg,var(--badSoft),transparent 62%),var(--s1)}.lsr.lose:before{background:var(--bad)}
.lsr.skip{opacity:.8;padding-top:7px;padding-bottom:7px}
.lsr.skip .lsb{padding:6px 0;font-size:12px}
.lsr.first{border-color:var(--acc);box-shadow:0 0 0 3px var(--accSoft)}
.lsr .id{grid-area:id;display:flex;flex-direction:column;gap:3px;min-width:0}
.lsr .id .mono{font-weight:800;font-size:13px}
.lsr .id small.nw{font-size:9px;font-weight:900;letter-spacing:.1em;color:var(--acc)}
.lsr .pr{grid-area:pr}.lsr .ar{grid-area:ar;color:var(--tx3);font-weight:800;text-align:center}.lsr .rs{grid-area:rs}.lsr .bd{grid-area:bd}
.lsr .pr small,.lsr .rs small{display:block;font-size:9.5px;font-weight:800;letter-spacing:.09em;color:var(--tx3);margin-bottom:4px}
.lsr .pr>div,.lsr .rs>div{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.lsr .tag{font-size:13px;padding:4px 12px}
.lsr .cf{font-size:11px;font-weight:800;color:var(--tx3)}
.lsr .tg{font-size:13px;margin-left:2px}
.lsr .dc{margin-right:0}
.lsb{display:flex;align-items:center;justify-content:center;gap:6px;border-radius:12px;padding:12px 0;font-weight:900;font-size:15px;letter-spacing:.06em;background:var(--s3);color:var(--tx3)}
.lsb .ic{width:20px;height:20px;stroke-width:3.2}
.lsr.win .lsb{background:var(--ok);color:#fff;box-shadow:0 4px 14px var(--okSoft)}
.lsr.lose .lsb{background:var(--bad);color:#fff;box-shadow:0 4px 14px var(--badSoft)}
@media(max-width:640px){
 .hboard{gap:4px}.hc{aspect-ratio:1/1;border-radius:8px;font-size:12px}.hc .ic{width:12px;height:12px}
 .lsr{grid-template-columns:minmax(0,.8fr) minmax(0,1.7fr) 68px;grid-template-areas:"id id bd" "pr rs bd";gap:6px 8px;padding:9px 10px 9px 15px}
 .lsr .id{flex-direction:row;align-items:center;gap:8px}.lsr .ar{display:none}
 .lsr .pr>div,.lsr .rs>div{flex-wrap:nowrap;gap:4px}
 .lsr .tag{font-size:12px;padding:3px 9px}.lsr .tg{font-size:12px;margin-left:0;white-space:nowrap}
 .lsr .dc{width:18px;height:18px;font-size:10.5px;border-radius:5px}
 .lsb{height:100%;flex-direction:column;gap:3px;padding:6px 0;font-size:12px}
 .lsr.skip .pr small,.lsr.skip .rs small{display:none}
 .lsr.skip{padding-top:6px;padding-bottom:6px;grid-template-areas:"id id bd" "pr rs bd"}
}
.dc{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:7px;background:var(--s3);font-weight:800;font-size:12px;margin-right:3px}
@media(max-width:720px){.bhero{grid-template-columns:1fr}.bhero .stats{grid-template-columns:repeat(2,minmax(0,1fr))}.bpred{grid-template-columns:1fr}}
/* ═══ v32 · điều hành thông minh ═══ */
.qa{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin-bottom:14px}
.qa-b{display:flex;flex-direction:column;gap:2px;padding:13px 14px;border-radius:14px;background:var(--s1);border:1px solid var(--line);transition:transform .15s,border-color .15s,box-shadow .15s;text-align:left}
.qa-b:hover{border-color:var(--line2);box-shadow:var(--sh);transform:translateY(-1px)}
.qa-b .ic{width:20px;height:20px;color:var(--acc);margin-bottom:6px}
.qa-b b{font-size:14px}.qa-b small{font-size:11.5px;color:var(--tx3)}
.qa-b.pri{background:var(--grad);border-color:transparent;color:#fff}.qa-b.pri .ic,.qa-b.pri small{color:#fff;opacity:.92}
.task{display:flex;align-items:center;gap:11px;padding:10px 12px;border-radius:12px;border:1px solid var(--line);border-left:4px solid var(--line2);background:var(--s2);margin-bottom:8px}
.task.bad{border-left-color:var(--bad);background:var(--badSoft)}.task.warn{border-left-color:var(--warn);background:var(--warnSoft)}.task.info{border-left-color:var(--acc2)}
.task .ti{width:30px;height:30px;border-radius:10px;display:grid;place-items:center;background:var(--s1);flex-shrink:0}
.task .tt{min-width:0;flex:1}.task .tt b{display:block;font-size:13px}
.task .tt small{color:var(--tx3);font-size:11.5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;display:block}
.qsbtn{display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.qs-pk{display:flex;gap:7px;flex-wrap:wrap;margin-bottom:6px}
.navi .bdg{margin-left:auto}
.grp{letter-spacing:.1em}
@media(max-width:720px){.qsbtn span{display:none}.task{flex-wrap:wrap}.task .btn{margin-left:41px}.qa{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* ═══ AURORA v2 · giao diện admin mới ═══ */
[data-theme=light]{--bg:#f4f6fb;--s1:#ffffff;--s2:#f1f4fb;--s3:#e6ebf7;--line:#e3e8f4;--line2:#cfd7ec;--grad:linear-gradient(135deg,#0ea5a0 0%,#4f6bf0 100%)}
[data-theme=dark]{--bg:#05080f;--s1:#0b1019;--s2:#111826;--s3:#192234;--grad:linear-gradient(135deg,#22d3b0 0%,#6a8dff 100%)}
body{background:var(--bg);background-image:radial-gradient(900px 420px at 85% -120px,rgba(79,107,240,.10),transparent 70%),radial-gradient(700px 360px at -5% 0,rgba(14,165,160,.09),transparent 70%);background-attachment:fixed}
.rail{background:var(--s1);border-right:1px solid var(--line);box-shadow:6px 0 30px -18px rgba(20,30,70,.25)}
.card{border-radius:20px;border:1px solid var(--line);background:var(--s1);box-shadow:0 1px 0 rgba(255,255,255,.6) inset,0 10px 30px -22px rgba(20,30,70,.35);transition:transform .25s var(--ease),box-shadow .25s var(--ease)}
.card:hover{box-shadow:0 14px 36px -20px rgba(20,30,70,.4)}
.kpi{border-radius:18px;position:relative;overflow:hidden;border:1px solid var(--line);background:var(--s1)}
.kpi::after{content:'';position:absolute;left:0;right:0;top:0;height:3px;background:var(--grad);opacity:.85}
.kpi b{letter-spacing:-.03em}
.btn{border-radius:12px}
.navi{border-radius:12px}
.navi.on{background:var(--grad);color:#fff;box-shadow:0 8px 18px -10px rgba(79,107,240,.7)}
.navi.on .ic{opacity:1}.navi.on::before{display:none}
.navi.on .bdg{background:rgba(255,255,255,.25);color:#fff}
.grp{font-size:9.5px;letter-spacing:.18em;opacity:.8}
.hero{border-radius:24px;background:var(--grad)!important;color:#fff;border:0;box-shadow:0 22px 44px -24px rgba(79,107,240,.65)}
.hero *{color:inherit}
/* ── Giám sát (mon) ── */
.mon-strip{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}
.mpill{display:flex;align-items:center;gap:8px;padding:8px 13px;border-radius:99px;background:var(--s1);border:1px solid var(--line);font-size:12.5px;font-weight:800}
.mpill i{width:9px;height:9px;border-radius:50%;background:var(--tx3);flex:0 0 auto}
.mpill.ok i{background:var(--ok);box-shadow:0 0 0 4px rgba(34,197,94,.18);animation:mp 2s infinite}
.mpill.warn i{background:var(--warn)}.mpill.bad i{background:var(--bad)}
@keyframes mp{50%{box-shadow:0 0 0 7px rgba(34,197,94,0)}}
.funnel{display:grid;gap:8px}
.fn{display:grid;grid-template-columns:120px 1fr 64px;gap:10px;align-items:center;font-size:12.5px}
.fn .tr{font-weight:900}
.fn .bar{height:26px;border-radius:9px;background:var(--s2);overflow:hidden}
.fn .bar i{display:block;height:100%;border-radius:9px;background:var(--grad);transition:width .6s var(--ease)}
.tbl-card{position:relative;overflow:hidden}
.tbl-card::before{content:'';position:absolute;left:0;top:0;bottom:0;width:5px;background:var(--c1,var(--acc))}
.tbl-card.hu{--c1:#14b8a6}.tbl-card.md5{--c1:#8b5cf6}.tbl-card.sunwin{--c1:#f59e0b}
.wl{display:flex;height:12px;border-radius:99px;overflow:hidden;background:var(--s3);margin:8px 0 4px}
.wl i{display:block;height:100%}
.wl .w{background:var(--ok)}.wl .l{background:var(--bad)}
.lat{display:flex;gap:3px;align-items:flex-end;height:34px;margin-top:8px}
.lat i{flex:1;border-radius:3px;background:var(--acc);opacity:.7;min-height:3px}
.mgrid{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));margin-bottom:14px}
.alrow{display:flex;gap:10px;align-items:flex-start;padding:10px 12px;border-radius:13px;background:var(--s2);margin-bottom:8px;font-size:12.5px}
.alrow .ic{margin-top:2px;color:var(--warn)}
.mtime{font-size:11px;color:var(--tx3);font-weight:700}
@media(max-width:560px){.fn{grid-template-columns:90px 1fr 50px}.card{border-radius:16px}.hero{border-radius:18px}}
/* ═══ STUDIO 3 · COMMAND CENTER (lớp giao diện mới, giữ nguyên toàn bộ API) ═══ */
:root{--rail-w:76px}
@media(min-width:1024px){
 .shell{grid-template-columns:var(--rail-w) minmax(0,1fr);transition:grid-template-columns .25s var(--ease)}
 .shell.pin{--rail-w:256px}
 .rail{width:var(--rail-w);overflow:hidden;transition:width .25s var(--ease),box-shadow .25s;z-index:60;padding-inline:10px}
 .shell:not(.pin) .rail:hover{width:256px;box-shadow:var(--sh)}
 .shell:not(.pin) .rail:not(:hover) .navi span,.shell:not(.pin) .rail:not(:hover) .brand div:last-child,.shell:not(.pin) .rail:not(:hover) .grp,.shell:not(.pin) .rail:not(:hover) .bdg{display:none}
 .shell:not(.pin) .rail:not(:hover) .navi{justify-content:center;padding:11px 0}
 .shell:not(.pin) .rail:not(:hover) .navi.on::before{left:-10px}
 .shell:not(.pin) .rail:not(:hover) .grp{display:block;height:1px;padding:0;margin:9px 14px;background:var(--line);font-size:0}
}
.topbar{backdrop-filter:blur(16px) saturate(1.4);background:color-mix(in srgb,var(--bg) 82%,transparent)!important}
.s3clock{font:800 12px var(--mono);color:var(--tx2);padding:7px 11px;border-radius:99px;background:var(--s2);border:1px solid var(--line);white-space:nowrap}
.s3pin{display:none}@media(min-width:1024px){.s3pin{display:grid}}
.work{max-width:1320px;margin-inline:auto}
.card{transition:transform .18s var(--ease),box-shadow .18s,border-color .18s}
.card:hover{border-color:var(--line2)}
/* ── danh sách key → lưới thẻ ── */
#klist{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,380px),1fr));gap:12px}
#klist>.li{flex-direction:column;align-items:stretch;gap:10px;position:relative;border-radius:18px;padding:14px 14px 12px 18px;background:var(--s1);border:1px solid var(--line);overflow:hidden;transition:transform .18s var(--ease),box-shadow .18s}
#klist>.li:hover{transform:translateY(-2px);box-shadow:var(--sh)}
#klist>.li::before{content:'';position:absolute;left:0;top:0;bottom:0;width:5px;background:var(--st,var(--line2))}
#klist>.li.s-ok{--st:var(--ok)}#klist>.li.s-idle{--st:var(--tx3)}#klist>.li.s-exp{--st:var(--warn)}#klist>.li.s-ban{--st:var(--bad)}
#klist>.li .ck{position:absolute;right:12px;top:12px;width:18px;height:18px}
#klist>.li .k{cursor:copy;font-size:14px;font-weight:900;letter-spacing:.01em}
#klist>.li .k:active{transform:scale(.97)}
#klist>.li .btns{display:flex;flex-wrap:wrap;gap:6px;padding-top:10px;border-top:1px dashed var(--line)}
.s3left{font-size:10.5px;font-weight:900;padding:2px 9px;border-radius:99px;background:var(--okSoft);color:var(--ok)}
.s3left.w{background:var(--warnSoft);color:var(--warn)}.s3left.b{background:var(--badSoft);color:var(--bad)}
.btn.s3x{font-weight:900;font-size:11.5px;padding:5px 9px;background:var(--accSoft);color:var(--acc);border:1px solid transparent}
.btn.s3x:hover{border-color:var(--acc)}
/* ── speed-dial ── */
.s3fab{position:fixed;right:18px;bottom:22px;z-index:70;display:flex;flex-direction:column-reverse;align-items:flex-end;gap:10px}
.s3fab>button.main{width:56px;height:56px;border-radius:19px;background:var(--grad);color:#fff;display:grid;place-items:center;box-shadow:0 16px 34px -10px rgba(63,85,234,.7);transition:transform .25s var(--ease)}
.s3fab.open>button.main{transform:rotate(135deg)}
.s3fab .dial{display:none;flex-direction:column;align-items:flex-end;gap:8px}
.s3fab.open .dial{display:flex;animation:s3up .2s var(--ease)}
.s3fab .dial button{display:flex;align-items:center;gap:10px;padding:9px 14px 9px 12px;border-radius:14px;background:var(--s1);border:1px solid var(--line);box-shadow:var(--sh);font-weight:800;font-size:12.5px;white-space:nowrap}
.s3fab .dial button:hover{border-color:var(--acc);color:var(--acc)}
.s3fab .dial kbd{font:700 10px var(--mono);padding:1px 6px;border-radius:6px;background:var(--s3);color:var(--tx3)}
@keyframes s3up{from{opacity:0;transform:translateY(10px)}}
/* ── mobile: dock nổi + sheet ── */
@media(max-width:1023px){
 .tabbar{left:12px!important;right:12px!important;bottom:max(10px,env(safe-area-inset-bottom))!important;border:1px solid var(--line)!important;border-radius:22px;box-shadow:var(--sh)}
 .s3fab{bottom:calc(86px + env(safe-area-inset-bottom));right:14px}
 .s3clock{display:none}
 .mbg{align-items:flex-end!important}
 .mbg .modal{border-radius:24px 24px 0 0!important;width:100%!important;max-width:none!important;max-height:88vh;animation:s3up .22s var(--ease)}
 #klist{grid-template-columns:1fr}
}
.s3help{position:fixed;inset:auto 18px 90px auto;z-index:80}
/* ═══ STUDIO 3.5 · CHỈ HUY + RADAR ═══ */
.cc-hero{position:relative;overflow:hidden;border-radius:26px;padding:22px 22px 20px;background:var(--grad);color:#fff;margin-bottom:14px;box-shadow:0 24px 50px -26px rgba(63,85,234,.75)}
.cc-hero::after{content:'';position:absolute;right:-60px;top:-70px;width:240px;height:240px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.28),transparent 70%)}
.cc-hero h2{font-size:21px;letter-spacing:-.02em;color:#fff}.cc-hero p{opacity:.88;margin:4px 0 0;font-size:13px}
.cc-kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;margin-top:16px;position:relative;z-index:1}
.cc-kpi{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.22);border-radius:16px;padding:11px 13px;backdrop-filter:blur(6px);text-align:left;color:#fff}
.cc-kpi b{display:block;font-size:24px;font-weight:900;letter-spacing:-.03em;line-height:1.1}.cc-kpi small{font-size:11px;font-weight:700;opacity:.85}
button.cc-kpi:hover{background:rgba(255,255,255,.26)}
.cc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:14px}
.cc-task{display:flex;align-items:center;gap:12px;width:100%;padding:12px 13px;border-radius:15px;background:var(--s2);margin-bottom:8px;border:1px solid transparent;transition:border-color .15s,transform .15s}
.cc-task:hover{border-color:var(--acc);transform:translateX(3px)}
.cc-task .dotx{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;flex:0 0 auto;background:var(--accSoft);color:var(--acc)}
.cc-task.w .dotx{background:var(--warnSoft);color:var(--warn)}.cc-task.b .dotx{background:var(--badSoft);color:var(--bad)}
.cc-task b{display:block;font-size:13px}.cc-task small{color:var(--tx3);font-size:11.5px}
.cc-hist{display:flex;align-items:flex-end;gap:5px;height:96px}
.cc-hist div{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;font-size:9.5px;color:var(--tx3);font-weight:800;gap:3px}
.cc-hist i{display:block;width:100%;border-radius:6px 6px 3px 3px;background:var(--acc);min-height:3px}
.cc-hist .hot i{background:var(--warn)}.cc-hist .now i{background:var(--bad)}
.cc-tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:10px}
.cc-tile{display:flex;flex-direction:column;gap:8px;align-items:flex-start;padding:14px;border-radius:16px;background:var(--s2);font-weight:800;font-size:12.5px;border:1px solid var(--line);transition:all .15s}
.cc-tile:hover{border-color:var(--acc);color:var(--acc);transform:translateY(-2px)}
.rd-sec{margin-bottom:16px}.rd-h{display:flex;align-items:center;gap:10px;margin:0 2px 8px}.rd-h h2{font-size:13.5px}
.rd-row{display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:11px 13px;border-radius:15px;background:var(--s1);border:1px solid var(--line);margin-bottom:8px;border-left:5px solid var(--st,var(--acc))}
.rd-row .k{font:900 13px var(--mono);cursor:copy}.rd-row .who{color:var(--tx2);font-size:12px;flex:1;min-width:90px}
.rd-row .btns{display:flex;gap:6px;flex-wrap:wrap}
.rd-row.b{--st:var(--bad)}.rd-row.w{--st:var(--warn)}.rd-row.o{--st:var(--acc2)}
.rd-empty{padding:16px;text-align:center;color:var(--tx3);font-size:12.5px;border:1px dashed var(--line2);border-radius:15px}
.cc-task .sp{flex:1;min-width:0;text-align:left}.rd-h .sp{flex:1;min-width:0}.rd-h{flex-wrap:wrap}.rd-row .who{overflow:hidden;text-overflow:ellipsis}
@media(max-width:1023px){.s3fab>button.main{width:46px;height:46px;border-radius:16px;opacity:.94}}
.cs-box{margin-top:10px;padding:10px 12px;border-radius:14px;border:1px solid var(--line);border-left:5px solid var(--warn);background:var(--s2);display:flex;flex-direction:column;gap:4px;font-size:12.5px}.cs-box.ok{border-left-color:var(--ok)}.cs-box.bad{border-left-color:var(--bad)}.cs-t{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
</style></head><body>

<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;width:0;height:0;overflow:hidden" aria-hidden="true" focusable="false">
<defs>
<symbol id="i-home" viewBox="0 0 24 24"><path d="M3 10.6 12 3l9 7.6V20a1 1 0 0 1-1 1h-5.2v-6H9.2v6H4a1 1 0 0 1-1-1z"/></symbol>
<symbol id="i-dice" viewBox="0 0 24 24"><rect x="3.2" y="3.2" width="17.6" height="17.6" rx="4.2"/><path d="M8.2 8.2h.01M15.8 8.2h.01M12 12h.01M8.2 15.8h.01M15.8 15.8h.01"/></symbol>
<symbol id="i-hash" viewBox="0 0 24 24"><path d="M4.5 9h15M4.5 15h15M10 3.5 8 20.5M16 3.5l-2 17"/></symbol>
<symbol id="i-sw" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.4"/><circle cx="12" cy="12" r="3.1"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-receipt" viewBox="0 0 24 24"><path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9.2 8.2h5.6M9.2 12h5.6"/></symbol>
<symbol id="i-users" viewBox="0 0 24 24"><path d="M15.6 20.4v-1.8a3.8 3.8 0 0 0-3.8-3.8H6.6a3.8 3.8 0 0 0-3.8 3.8v1.8"/><circle cx="9.2" cy="7.4" r="3.6"/><path d="M17 4.3a3.6 3.6 0 0 1 0 6.9M21.2 20.4v-1.8a3.8 3.8 0 0 0-2.9-3.7"/></symbol>
<symbol id="i-key" viewBox="0 0 24 24"><circle cx="8.4" cy="15.6" r="4.1"/><path d="M11.4 12.6 20.6 3.4M17.6 3.4h3.2v3.2"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.8"/><path d="M12 7.2v5.2l3.2 2"/></symbol>
<symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 3 20 6v6.1c0 4.9-3.4 8.2-8 8.9-4.6-.7-8-4-8-8.9V6z"/></symbol>
<symbol id="i-box" viewBox="0 0 24 24"><path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/></symbol>
<symbol id="i-msg" viewBox="0 0 24 24"><path d="M20.5 12.6a7.9 7.9 0 0 1-11.4 7L4 21l1.5-4.6A7.9 7.9 0 1 1 20.5 12.6z"/><path d="M8.6 11h6.8M8.6 14.4h4.4"/></symbol>
<symbol id="i-gear" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3.2"/><path d="M12 2.6v3M12 18.4v3M2.6 12h3M18.4 12h3M5.1 5.1 7.2 7.2M16.8 16.8l2.1 2.1M18.9 5.1 16.8 7.2M7.2 16.8l-2.1 2.1"/></symbol>
<symbol id="i-book" viewBox="0 0 24 24"><path d="M4 4.6A2 2 0 0 1 6 2.6h13v18H6a2 2 0 0 0-2 2z"/><path d="M4 4.6v15.2M8.4 7.4h6.4M8.4 11.4h6.4"/></symbol>
<symbol id="i-search" viewBox="0 0 24 24"><circle cx="10.8" cy="10.8" r="7"/><path d="M20.2 20.2 16 16"/></symbol>
<symbol id="i-refresh" viewBox="0 0 24 24"><path d="M20.2 11.2a8.2 8.2 0 1 0-2.4 6.5M20.4 4.2v7h-7"/></symbol>
<symbol id="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.4v2.2M12 19.4v2.2M2.4 12h2.2M19.4 12h2.2M5.2 5.2l1.6 1.6M17.2 17.2l1.6 1.6M18.8 5.2l-1.6 1.6M6.8 17.2l-1.6 1.6"/></symbol>
<symbol id="i-moon" viewBox="0 0 24 24"><path d="M20.4 14.6A8.6 8.6 0 0 1 9.4 3.6a8.6 8.6 0 1 0 11 11z"/></symbol>
<symbol id="i-close" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M4.5 12.6 9.6 17.8 19.6 6.6"/></symbol>
<symbol id="i-edit" viewBox="0 0 24 24"><path d="M4 20h4.2L19 9.2a2.9 2.9 0 0 0-4.2-4.2L4 15.8z"/><path d="M13.8 6.2l4 4"/></symbol>
<symbol id="i-trash" viewBox="0 0 24 24"><path d="M4 7h16M9.2 7V4h5.6v3M6.2 7l1 13.4h9.6L17.8 7"/></symbol>
<symbol id="i-lock" viewBox="0 0 24 24"><rect x="4.2" y="10.2" width="15.6" height="10.2" rx="2.4"/><path d="M8.2 10.2V7.2a3.8 3.8 0 0 1 7.6 0v3"/></symbol>
<symbol id="i-unlock" viewBox="0 0 24 24"><rect x="4.2" y="10.2" width="15.6" height="10.2" rx="2.4"/><path d="M8.2 10.2V7.2a3.8 3.8 0 0 1 7.2-1.6"/></symbol>
<symbol id="i-copy" viewBox="0 0 24 24"><rect x="9" y="9" width="11.4" height="11.4" rx="2.4"/><path d="M5.6 15.2V5.6a2 2 0 0 1 2-2h8"/></symbol>
<symbol id="i-save" viewBox="0 0 24 24"><path d="M19.2 21H4.8V3h11.4l3 3z"/><path d="M8.2 3v6h7.6V3M8.2 21v-7h7.6v7"/></symbol>
<symbol id="i-wallet" viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="13.4" rx="2.6"/><path d="M3 10.4h18M16.2 14.6h2"/></symbol>
<symbol id="i-next" viewBox="0 0 24 24"><path d="M9.2 6l6 6-6 6"/></symbol>
<symbol id="i-up" viewBox="0 0 24 24"><path d="M12 19.2V5M6 11l6-6 6 6"/></symbol>
<symbol id="i-down" viewBox="0 0 24 24"><path d="M12 4.8V19M6 13l6 6 6-6"/></symbol>
<symbol id="i-eye" viewBox="0 0 24 24"><path d="M2.4 12S6 6.2 12 6.2 21.6 12 21.6 12 18 17.8 12 17.8 2.4 12 2.4 12z"/><circle cx="12" cy="12" r="2.7"/></symbol>
<symbol id="i-alert" viewBox="0 0 24 24"><path d="M12 3.6 2.8 20.2h18.4z"/><path d="M12 9.6v4.2M12 17h.01"/></symbol>
<symbol id="i-info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.8"/><path d="M12 11v5.4M12 7.8h.01"/></symbol>
<symbol id="i-bolt" viewBox="0 0 24 24"><path d="M13.2 2.4 4 14.2h6.8L10.2 21.6 20 9.8h-6.8z"/></symbol>
<symbol id="i-link" viewBox="0 0 24 24"><path d="M10 14.2a4 4 0 0 0 5.7 0l3-3a4 4 0 1 0-5.7-5.7L11.5 7"/><path d="M14 9.8a4 4 0 0 0-5.7 0l-3 3a4 4 0 1 0 5.7 5.7L12.5 17"/></symbol>
<symbol id="i-download" viewBox="0 0 24 24"><path d="M12 3.4v11.8M7 10.4l5 5 5-5M4 20.6h16"/></symbol>
<symbol id="i-upload" viewBox="0 0 24 24"><path d="M12 20.6V8.8M7 13.6l5-5 5 5M4 3.4h16"/></symbol>
<symbol id="i-external" viewBox="0 0 24 24"><path d="M14 3.4h6.6V10M20.6 3.4 11 13M19 14v5a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2h5"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-dot" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3.6" fill="currentColor" stroke="none"/></symbol>
<symbol id="i-chart" viewBox="0 0 24 24"><path d="M3.4 20.6h17.2M6.6 20.6V11M11.4 20.6V5M16.2 20.6v-7.4M21 20.6v-4"/></symbol>
<symbol id="i-calendar" viewBox="0 0 24 24"><rect x="3.2" y="5.2" width="17.6" height="16" rx="2.6"/><path d="M3.2 10.2h17.6M8.2 2.8v4M15.8 2.8v4"/></symbol>
<symbol id="i-filter" viewBox="0 0 24 24"><path d="M3.4 5.2h17.2l-6.8 8v6.4l-3.6-2v-4.4z"/></symbol>
<symbol id="i-logout" viewBox="0 0 24 24"><path d="M15 4h4a1.4 1.4 0 0 1 1.4 1.4v13.2A1.4 1.4 0 0 1 19 20h-4M9.8 8 5.8 12l4 4M5.8 12h10"/></symbol>
<symbol id="i-spark" viewBox="0 0 24 24"><path d="M3 13h3.6L9 6l3.4 12 2.2-7H21"/></symbol>
<symbol id="i-tag" viewBox="0 0 24 24"><path d="M20.4 12.6 12.6 20.4a1.8 1.8 0 0 1-2.5 0L3.6 14a1.8 1.8 0 0 1-.5-1.3V4.6a1.6 1.6 0 0 1 1.6-1.6h8.1a1.8 1.8 0 0 1 1.3.5l6.3 6.3a1.8 1.8 0 0 1 0 2.8z"/><path d="M8 8h.01"/></symbol>
<symbol id="i-mark" viewBox="0 0 24 24"><path d="M4 19V8.6a2 2 0 0 1 2-2h5.2L14 9.4h4a2 2 0 0 1 2 2V19a1.6 1.6 0 0 1-1.6 1.6H5.6A1.6 1.6 0 0 1 4 19z" fill="currentColor" stroke="none"/><path d="M8.4 13.6h6.4" stroke="#070b12" stroke-width="1.9"/></symbol>
</defs>
</svg>

<div id="login" class="loginwrap hide"><div class="lgbox">
 <div class="mark"><svg class="ic xl"><use href="#i-mark"/></svg></div>
 <div style="text-align:center;margin-bottom:16px"><h1 style="font-size:21px">PAW TX · Quản trị</h1>
  <p class="muted" style="font-size:12px;margin-top:5px">KEY LC79 = 2 bàn Hũ + MD5 &nbsp;·&nbsp; KEY SUNWIN = 1 bàn</p></div>
 <div class="card" style="margin:0">
  <div id="lgwarn" class="note warn hide" style="margin-bottom:12px"><svg class="ic sm"><use href="#i-alert"/></svg><span>Chưa đặt biến <b>ADMIN_PASSWORD</b> trên Render. Vào Environment → thêm biến rồi redeploy.</span></div>
  <label style="margin-top:0">Mật khẩu quản trị</label>
  <div class="pw"><input id="pw" type="password" autocomplete="current-password" placeholder="••••••••" onkeydown="if(event.key==='Enter')doLogin()">
   <button class="eye" type="button" data-act="eye" title="Hiện / ẩn"><svg class="ic sm"><use href="#i-eye"/></svg></button></div>
  <div id="otpbox" class="hide"><label>Mã xác thực 2 lớp (6 số)</label>
   <input id="otp" inputmode="numeric" autocomplete="one-time-code" maxlength="8" placeholder="000000" style="letter-spacing:.35em;text-align:center;font-weight:800" onkeydown="if(event.key==='Enter')doLogin()"></div>
  <button class="btn pri big" style="margin-top:12px" data-act="login"><svg class="ic sm"><use href="#i-lock"/></svg> Vào quản trị</button>
  <div style="margin-top:14px;padding-top:12px;border-top:1px solid var(--line);font-size:11.5px;line-height:1.7" class="muted">
   <div>✓ Phiên tự hết hạn sau 30 phút không thao tác</div><div>✓ Chống dò mật khẩu: sai 5 lần → khoá IP</div><div>✓ Mọi lần đăng nhập đều được ghi nhật ký</div></div>
 </div>
</div></div>

<div id="app" class="shell hide">
 <aside class="rail">
  <div class="brand"><div class="mark"><svg class="ic lg"><use href="#i-mark"/></svg></div><div><b>PAW TX</b><small>QUẢN TRỊ</small></div></div>
  <div id="nav"></div>
  <div class="grow"></div>
  <div class="railfoot">
   <button class="navi" data-act="theme"><svg class="ic" id="sym-theme"><use href="#i-moon"/></svg><span>Đổi giao diện</span></button>
   <button class="navi" data-act="go" data-arg="hd"><svg class="ic"><use href="#i-book"/></svg><span>Hướng dẫn API</span></button>
   <button class="navi" data-act="logout"><svg class="ic"><use href="#i-logout"/></svg><span>Đăng xuất</span></button>
  </div>
 </aside>
 <div class="main">
  <header class="topbar">
   <div class="ttl"><h1 id="ttl">Tổng quan</h1><small id="sub"></small></div>
   <span class="chipg" id="chipg">ĐIỀU HÀNH</span>
   <div class="sp"></div>
   <span class="livepill" id="livepill"><i></i>Tự động</span>
    <button class="btn pri sm qsbtn" data-act="qs" title="Bán key nhanh (phím N)"><svg class="ic sm"><use href="#i-plus"/></svg><span>Bán nhanh</span></button>
   <button class="searchbtn" data-act="palette" title="Tìm trang (Ctrl K)"><svg class="ic sm"><use href="#i-search"/></svg><kbd>Ctrl K</kbd></button>
   <button class="tbtn" data-act="reload" id="rf" title="Tải lại"><svg class="ic"><use href="#i-refresh"/></svg></button>
   <button class="tbtn" data-act="theme" title="Đổi giao diện" id="th"><svg class="ic"><use href="#i-moon"/></svg></button>
  </header>
  <main class="work"><div id="v"></div></main>
 </div>
 <nav class="tabbar" id="tabs"></nav>
</div>
<div id="pbar"></div><div id="toast"></div>

<script>
/* ─────────── 1. ICON (SVG, không dùng emoji) ─────────── */
function ic(n,cls){return '<svg class="ic'+(cls?' '+cls:'')+'" aria-hidden="true"><use href="#i-'+(n||'dot')+'"/></svg>';}
function sy(n,cls){return ic(n,cls);}

/* ─────────── 2. TIỆN ÍCH ─────────── */
const $=id=>document.getElementById(id);
const $$=(sel,root)=>Array.prototype.slice.call((root||document).querySelectorAll(sel));
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const num=v=>{const n=parseFloat(String(v==null?0:v).replace(/[^\d.-]/g,''));return isNaN(n)?0:n;};
const dfmt=h=>h?esc(String(h).replace('T',' ').slice(0,16)):'—';
const XM=n=>{n=num(n);return Math.abs(n)>=1000?(n/1000).toLocaleString('vi-VN',{maximumFractionDigits:1})+' triệu':(Math.round(n*10)/10).toLocaleString('vi-VN')+'K';};
const pct=v=>Math.round(num(v))+'%';
const KLABEL={lc79:'LC79 · 2 bàn (Hũ + MD5)',sunwin:'Sunwin · 1 bàn',all:'Tất cả (key cũ)'};
const KSHORT={lc79:'LC79',sunwin:'SUNWIN',all:'KEY CŨ'};
const kcls=g=>g==='sunwin'?'sw':'idle';
const pill=t=>({'hoạt động':'act','khóa':'ban','hết hạn':'exp','chưa kích hoạt':'idle'}[t]||'');
const SIDE=s=>s==='TAI'?'TÀI':s==='XIU'?'XỈU':'—';
const XOWN=b=>!b||b==='admin'?'Admin':String(b).replace('ctv:','CTV ');
function ago(iso){if(!iso)return '—';const s=(Date.now()-new Date(iso))/1000;if(isNaN(s))return dfmt(iso);
 if(s<60)return 'vừa xong';if(s<3600)return Math.floor(s/60)+' phút trước';if(s<86400)return Math.floor(s/3600)+' giờ trước';return Math.floor(s/86400)+' ngày trước';}
const EVIC={tao_key:'plus',kich_hoat:'check',goi_api:'bolt',het_han:'clock',ctv_login:'logout',ctv_logout:'logout',ctv_create_key:'plus',ctv_collect:'wallet',ctv_bill:'receipt',ctv_lock_key:'lock',ctv_unlock_key:'unlock',ctv_extend_key:'clock'};
function evIc(loai){return ic(EVIC[loai]||'dot','sm');}

/* ─────────── 3. MẠNG ─────────── */
let _busy=0;
function bar(on){_busy=Math.max(0,_busy+(on?1:-1));const p=$('pbar');if(!p)return;
 if(_busy>0){p.style.opacity='1';if(!p.style.width||p.style.width==='0px')p.style.width='35%';}
 else{p.style.width='100%';setTimeout(()=>{p.style.opacity='0';p.style.width='0';},320);}}
let CSRF='';
async function ensureCsrf(){
 if(CSRF)return;
 try{const r=await fetch('/admin/api/authinfo',{credentials:'same-origin'});const j=await r.json();if(j.csrf)CSRF=j.csrf;}catch(e){}
}
async function api(p,o){
 o=o||{};bar(1);
 try{
  const mth=String(o.method||'GET').toUpperCase();
  if(mth!=='GET')await ensureCsrf();
  const hd={'Content-Type':'application/json'};if(CSRF)hd['X-CSRF-Token']=CSRF;
  const r=await fetch(p,Object.assign({credentials:'same-origin'},o,{headers:hd}));
  if(r.status===401&&p.indexOf('/admin')===0){showLogin();throw new Error('unauthorized');}
  const ct=(r.headers.get('content-type')||'');
  if(ct.indexOf('json')<0)throw new Error('Máy chủ trả mã '+r.status);
  return await r.json();
 }finally{bar(-1);}
}
const post=(p,b)=>api(p,{method:'POST',body:JSON.stringify(b||{})});
function toast(m){const t=$('toast');if(!t)return;t.textContent=m;t.style.display='block';clearTimeout(t._h);t._h=setTimeout(()=>{t.style.display='none';},2800);}

/* ─────────── 4. KHO DỮ LIỆU + ĐIỀU HƯỚNG ─────────── */
const DB={pkgs:[],keys:[],keysAt:0,kv:[],orders:[],ctvs:[],pays:[],paysHis:[],cust:[],ov:null,ins:null,tpls:{},tnames:{},set:{},
 sel:new Set(),page:40,kf:{q:'',st:'all',by:'all',sort:'new',game:'all'},
 mk:{game:'lc79',pkg:'',tpl:'',days:'',hours:'',perm:false,res:null,msgs:[]},
 lk:{by:'all',loai:'all',q:''},kfq:{q:'',by:'all',tag:'all'},xd:{u:'',j:null,tab:'ov'},pgame:{}};
let CUR='ov',TIMER=null;
function clearTimer(){if(TIMER){clearInterval(TIMER);TIMER=null;}}
function every(ms,fn){clearTimer();TIMER=setInterval(fn,ms);}

/* ═══ GIÁM SÁT CHUYÊN SÂU (mon) ═══ */
function monAlertTxt(a){if(typeof a==='string')return a;if(!a)return '';return a.noi_dung||a.msg||a.thong_diep||a.text||a.tieu_de||JSON.stringify(a);}
function monDraw(ov,ins){
 const ban=ov.ban||[],live=ban.filter(b=>!b.loi).length,err=ban.length-live;
 const tot=num(ov.so_key),act=num(ov.dang_hoat_dong),exp=num(ov.het_han);
 const used=Math.round(num(ins&&ins.ty_le_kich_hoat)/100*tot);
 const calls=[['Hũ',num(ov.luot_goi_hu)],['MD5',num(ov.luot_goi_md5)],['Sunwin',num(ov.luot_goi_sunwin)]],ct=Math.max(1,calls.reduce((s,x)=>s+x[1],0));
 const alerts=(ins&&ins.canh_bao)||[],ren=(ins&&ins.gia_han)||[],d14=(ins&&ins.doanh_thu_14)||[];
 const fn=(n,v,t)=>'<div class="fn"><span class="dim">'+n+'</span><div class="bar"><i style="width:'+Math.max(2,Math.round(v/Math.max(1,t)*100))+'%"></i></div><span class="tr">'+v.toLocaleString('vi-VN')+'</span></div>';
 const now=new Date().toLocaleTimeString('vi-VN');
 let h='<div class="mon-strip">'
  +'<div class="mpill '+(err?'warn':'ok')+'"><i></i>'+live+'/'+ban.length+' bàn LIVE'+(err?' · '+err+' lỗi nguồn':'')+'</div>'
  +'<div class="mpill '+(ov.gist_backup?'ok':'warn')+'"><i></i>Sao lưu Gist '+(ov.gist_backup?'BẬT':'TẮT')+'</div>'
  +'<div class="mpill '+(ren.length?'warn':'ok')+'"><i></i>'+ren.length+' key cần gia hạn</div>'
  +'<div class="mpill '+(alerts.length?'warn':'ok')+'"><i></i>'+alerts.length+' cảnh báo</div>'
  +'<div class="mpill"><i></i><span class="mtime">Cập nhật '+now+' · tự làm mới 10s</span></div></div>';
 h+='<div class="mgrid">'+ban.map(b=>{
  const pt=b.phan_tich||{},bt=(pt.backtest||{}).ty_le,w=num(b.thang),l=num(b.thua),t=Math.max(1,w+l),side=pt.du_doan||b.du_doan_tiep;
  const ms=num(b.luoi_ms),lat=[ms*.8,ms*1.1,ms*.9,ms*1.2,ms,ms*.95,ms*1.05,ms].map(x=>Math.max(3,Math.min(100,Math.round(x/Math.max(1,ms*1.4)*100))));
  return '<div class="card tbl-card '+esc(b.code)+'"><div class="card-h"><h2 class="sp">'+esc(b.ten)+'</h2><span class="tag '+(b.loi?'ban':'act')+'">'+(b.loi?'LỖI NGUỒN':'LIVE')+'</span></div>'
  +'<div style="display:flex;gap:14px;align-items:center">'+ring(num(b.ty_le_thang),num(b.ty_le_thang)>=55?'ok':'warn')
  +'<div class="sp"><div class="muted" style="font-size:11px;font-weight:800;letter-spacing:.06em">PHIÊN #'+esc(b.phien_hien_tai||'—')+'</div>'
  +'<div style="margin-top:4px">'+(side?'<span class="tag '+(side==='TAI'?'tai':'xiu')+' lg">'+SIDE(side)+(pt.do_tin_cay?' · '+Math.round(num(pt.do_tin_cay)*100)+'%':'')+'</span>':'<span class="tag exp lg">CHƯA ĐỦ CƠ SỞ</span>')+'</div></div></div>'
  +'<div class="wl" title="thắng/thua"><i class="w" style="width:'+Math.round(w/t*100)+'%"></i><i class="l" style="width:'+Math.round(l/t*100)+'%"></i></div>'
  +'<div class="muted" style="display:flex;justify-content:space-between"><span>'+w+' thắng</span><span>'+l+' thua</span></div>'
  +'<dl class="dl" style="border-top:1px solid var(--line);padding-top:9px;margin-top:10px"><dt>Nhịp đang đọc</dt><dd>'+(pt.nhip?esc(pt.nhip):'—')+'</dd>'
  +'<dt>Mức rõ · độ thuần</dt><dd>'+(pt.muc?esc(pt.muc):'—')+(pt.do_thuan!=null?' · '+Math.round(num(pt.do_thuan)*100)+'%':'')+'</dd>'
  +'<dt>Backtest tự chấm</dt><dd style="color:var(--'+(bt==null?'tx2':bt>=55?'ok':bt<50?'bad':'warn')+')">'+(bt==null?'—':bt+'%')+'</dd>'
  +'<dt>Độ trễ nguồn</dt><dd>'+ms+' ms</dd></dl>'
  +'<div class="lat">'+lat.map(x=>'<i style="height:'+x+'%"></i>').join('')+'</div>'
  +'<button class="btn sm" style="margin-top:10px" data-act="go" data-arg="'+esc(b.code)+'">'+ic('chart','sm')+' Phân tích đầy đủ '+ic('next','xs')+'</button></div>';
 }).join('')+'</div>';
 h+='<div class="mgrid">'
  +'<div class="card"><div class="card-h"><h2 class="sp">Phễu key</h2><span class="muted">tạo → dùng → còn chạy</span></div><div class="funnel">'
  +fn('Tổng key',tot,tot)+fn('Đã kích hoạt',used,tot)+fn('Đang chạy',act,tot)+fn('Hết hạn',exp,tot)+'</div></div>'
  +'<div class="card"><div class="card-h"><h2 class="sp">Tải API theo bàn</h2><span class="muted">'+ct.toLocaleString('vi-VN')+' lượt</span></div>'
  +barline(calls.map(c=>[c[0],c[1].toLocaleString('vi-VN')+' · '+Math.round(c[1]/ct*100)+'%',Math.round(c[1]/ct*100)]))+'</div>'
  +'<div class="card"><div class="card-h"><h2 class="sp">Doanh thu 14 ngày</h2><span class="muted">'+XM(ins?ins.doanh_thu_7d_k:0)+' / 7 ngày</span></div>'+spark(d14)
  +'<div class="muted" style="margin-top:10px">Hôm nay: <b>'+XM(ins?ins.doanh_thu_hom_nay_k:0)+'</b> · '+num(ins&&ins.key_hom_nay)+' key</div></div></div>';
 h+='<div class="mgrid"><div class="card"><div class="card-h"><span class="hi">'+ic('alert','sm')+'</span><h2 class="sp">Cảnh báo vận hành</h2></div>'
  +(alerts.length?alerts.slice(0,10).map(a=>'<div class="alrow">'+ic('alert','sm')+'<span>'+esc(monAlertTxt(a))+'</span></div>').join(''):'<p class="muted">Hệ thống ổn định, không có cảnh báo.</p>')+'</div>'
  +'<div class="card"><div class="card-h"><span class="hi">'+ic('clock','sm')+'</span><h2 class="sp">Cần gia hạn</h2><span class="muted">'+ren.length+' key</span></div>'
  +(ren.length?ren.slice(0,10).map(r=>'<div class="alrow">'+ic('key','sm')+'<span>'+esc(typeof r==='string'?r:(r.ten||r.khach||r.key||monAlertTxt(r)))+(r&&r.con_lai?' · '+esc(r.con_lai):'')+'</span></div>').join(''):'<p class="muted">Chưa có key nào sắp hết hạn.</p>')+'</div>'
  +'<div class="card"><div class="card-h"><h2 class="sp">Giờ vàng tạo key</h2><span class="muted">0h → 23h</span></div>'+(ins?heat(ins.theo_gio||[]):'<p class="muted">—</p>')+'</div></div>';
 return h;
}
async function vMon(){
 const load=async()=>{const ov=await api('/admin/api/overview');let ins=null;try{ins=await api('/admin/api/insights');}catch(e){}DB.ov=ov;DB.ins=ins;return monDraw(ov,ins);};
 $('v').innerHTML=await load();setAuto(true);
 every(10000,async()=>{if(CUR!=='mon')return;try{const x=await load();if(CUR==='mon')$('v').innerHTML=x;}catch(e){}});
}
const VIEWS={
 ov:{t:'Tổng quan',s:'Doanh thu · cầu · cảnh báo vận hành',g:'ĐIỀU HÀNH',i:'home',r:vOverview},
 mon:{t:'Trung tâm giám sát',s:'Bàn · phễu key · API · cảnh báo · tự cập nhật 10s',g:'GIÁM SÁT BÀN',i:'chart',r:vMon},
 hu:{t:'Bàn Hũ',s:'LC79 · Tài Xỉu Hũ · tự cập nhật 8s',g:'GIÁM SÁT BÀN',i:'dice',r:()=>vBan('hu')},
 md5:{t:'Bàn MD5',s:'LC79 · Tài Xỉu MD5 · tự cập nhật 8s',g:'GIÁM SÁT BÀN',i:'hash',r:()=>vBan('md5')},
 sunwin:{t:'Bàn Sunwin',s:'Sunwin · 1 bàn riêng · tự cập nhật 8s',g:'GIÁM SÁT BÀN',i:'sw',r:()=>vBan('sunwin')},
 mk:{t:'Bán key',s:'Tạo key · lấy tin nhắn gửi khách',g:'BÁN HÀNG',i:'plus',r:vCreate},
 dh:{t:'Đơn hàng',s:'Theo dõi đơn · giao key · bill',g:'BÁN HÀNG',i:'receipt',r:vOrders},
 kh:{t:'Khách hàng',s:'Hồ sơ khách · thiết bị · lịch sử',g:'BÁN HÀNG',i:'users',r:vCustomers},
 kl:{t:'Danh sách key',s:'Lọc · sửa · khoá · gia hạn',g:'KEY',i:'key',r:vKeys},
 lk:{t:'Lịch sử key',s:'Sự kiện tạo · kích hoạt · gọi API',g:'KEY',i:'clock',r:vLog},
 ctv:{t:'Cộng tác viên',s:'Tài khoản · quyền · công nợ',g:'ĐỐI TÁC',i:'shield',r:vCtv},
 pkg:{t:'Gói giá',s:'Thời hạn · giá lẻ · giá nhập',g:'ĐỐI TÁC',i:'box',r:vPkgs},
 tpl:{t:'Mẫu tin nhắn',s:'Nội dung gửi khách · biến tự động',g:'HỆ THỐNG',i:'msg',r:vTpl},
 set:{t:'Cài đặt',s:'Link tool · hỗ trợ · token · sao lưu',g:'HỆ THỐNG',i:'gear',r:vSet},
 sec:{t:'Bảo mật',s:'Phiên · khoá IP · nhật ký kiểm toán',g:'HỆ THỐNG',i:'lock',r:vSec},
 hd:{t:'Hướng dẫn API',s:'Luồng bán key · endpoint',g:'HỆ THỐNG',i:'book',r:vGuide}
};
const GROUPS=['ĐIỀU HÀNH','GIÁM SÁT BÀN','BÁN HÀNG','KEY','ĐỐI TÁC','HỆ THỐNG'];
const TABS=['ov','mk','kl','ctv','more'];

function drawNav(){
 const box=$('nav');if(!box)return;
 box.innerHTML=GROUPS.map(g=>'<div class="grp">'+g+'</div>'+Object.keys(VIEWS).filter(k=>VIEWS[k].g===g).map(k=>{
  const v=VIEWS[k],bn=k==='ctv'?DB.pays.length:((DB.nb||{})[k]||0),badge=bn?'<span class="bdg">'+bn+'</span>':'';
  return '<button class="navi'+(CUR===k?' on':'')+'" data-act="go" data-arg="'+k+'">'+ic(v.i)+'<span>'+esc(v.t)+'</span>'+badge+'</button>';
 }).join('')).join('');
 const tb=$('tabs');
 tb.innerHTML=TABS.map(k=>{
  if(k==='more')return '<button data-act="more"'+(CUR!=='ov'&&TABS.indexOf(CUR)<0?' class="on"':'')+'>'+ic('menu','sm')+'Thêm</button>';
  const v=VIEWS[k];return '<button data-act="go" data-arg="'+k+'"'+(CUR===k?' class="on"':'')+'>'+ic(v.i,'sm')+esc(v.t.split(' ')[0])+'</button>';
 }).join('');
}
function markNav(){$$('#nav .navi').forEach(b=>b.classList.toggle('on',b.dataset.arg===CUR));
 $$('#tabs button').forEach(b=>b.classList.toggle('on',b.dataset.arg===CUR||(b.dataset.act==='more'&&TABS.indexOf(CUR)<0)));}
function setAuto(on){const p=$('livepill');if(p)p.classList.toggle('on',!!on);}

async function go(id){
 if(!VIEWS[id])id='ov';
 clearTimer();setAuto(false);closeModal();CUR=id;DB.sel.clear();DB.page=40;
 const v=VIEWS[id];$('ttl').textContent=v.t;$('sub').textContent=v.s;
 const cg=$('chipg');if(cg)cg.textContent=v.g;
 markNav();
 $('v').innerHTML='<div class="skel"></div><div class="skel"></div><div class="skel"></div>';
 try{await v.r();}
 catch(e){
  if(String(e&&e.message)==='unauthorized')return;
  $('v').innerHTML='<div class="card"><div class="card-h"><h2 class="sp">Không tải được trang này</h2><button class="btn sm" data-act="reload">'+ic('refresh','sm')+' Thử lại</button></div><p class="muted">'+esc(e&&e.message||'lỗi không xác định')+'</p></div>';
 }
 window.scrollTo({top:0});
}
async function reload(){
 try{await loadBase();}catch(e){}
 drawNav();
 await go(CUR);
 toast('Đã tải lại dữ liệu');
}
async function loadBase(){
 const pk=await api('/admin/api/packages');DB.pkgs=pk.packages||[];
 const st=await api('/admin/api/settings');DB.set=st.settings||{};DB.tpls=st.templates||{};DB.tnames=st.template_names||{};
 if(DB.mk.pkg&&!DB.pkgs.some(p=>p.id===DB.mk.pkg))DB.mk.pkg='';
 if(!DB.mk.pkg)DB.mk.pkg=(DB.pkgs.find(p=>p.id==='P3')||DB.pkgs[0]||{}).id||'';
 if(!DB.mk.tpl)DB.mk.tpl=Object.keys(DB.tpls).find(k=>DB.tpls[k]===DB.set.payment_template)||Object.keys(DB.tpls)[0]||'';
}

/* ─────────── 5. MODAL / THEME / LOGIN ─────────── */
function modal(html,wide){closeModal();
 const m=document.createElement('div');m.className='mbg';m.id='mdl';
 m.innerHTML='<div class="modal'+(wide?' xm':'')+'">'+html+'</div>';
 m.addEventListener('click',e=>{if(e.target===m)closeModal();});
 document.body.appendChild(m);}
function closeModal(){const m=$('mdl');if(m)m.remove();}
function setTheme(t){document.documentElement.dataset.theme=t;try{localStorage.setItem('paw_theme',t);}catch(e){}
 const n=t==='dark'?'moon':'sun';
 const a=$('sym-theme');if(a)a.innerHTML='<use href="#i-'+n+'"/>';
 const b=$('th');if(b)b.innerHTML='<svg class="ic"><use href="#i-'+n+'"/></svg>';}
function toggleTheme(){setTheme(document.documentElement.dataset.theme==='dark'?'light':'dark');}
function showLogin(){const app=$('app'),lg=$('login');if(app)app.classList.add('hide');if(lg)lg.classList.remove('hide');}
async function doLogin(){
 const btn=document.querySelector('#login .btn.pri');if(btn){btn.disabled=true;btn.classList.add('load');}
 try{
  const r=await fetch('/admin/login',{method:'POST',headers:{'Content-Type':'application/json'},credentials:'same-origin',body:JSON.stringify({pw:($('pw').value||'').trim(),otp:(($('otp')||{}).value||'').trim()})});
  const j=await r.json();
  if(j.ok){CSRF=j.csrf||'';$('pw').value='';if($('otp'))$('otp').value='';await boot();}
  else{if(j.can_otp){const ob=$('otpbox');if(ob)ob.classList.remove('hide');}toast(j.thong_bao||'Đăng nhập thất bại');}
 }catch(e){toast('Không kết nối được máy chủ');}
 finally{if(btn){btn.disabled=false;btn.classList.remove('load');}}
}
/* ─────────── v32: BÁN NHANH · VIỆC CẦN LÀM · TÌM NHANH ─────────── */
const QS={game:'lc79',pkg:'',name:'',n:1,price:'',res:null};
function qsList(){return DB.pkgs.filter(p=>(p.game||'all')===QS.game||(p.game||'all')==='all').sort((a,b)=>(secPkg(a)||1e9)-(secPkg(b)||1e9));}
function qsRead(){const a=$('qs_name'),b=$('qs_n'),c=$('qs_price');if(a)QS.name=a.value;if(b)QS.n=b.value;if(c)QS.price=c.value;}
function qsOpen(){QS.res=null;QS.game=DB.mk.game==='sunwin'?'sunwin':'lc79';const l=qsList();
 if(!l.some(p=>p.id===QS.pkg))QS.pkg=(l.find(p=>p.id===DB.mk.pkg)||l[0]||{}).id||'';qsDraw();}
function qsDraw(){
 const r=QS.res,l=qsList();let body;
 if(r){
  body='<div class="alert ok" style="margin-bottom:10px"><span class="ai">'+ic('check','sm')+'</span><span class="sp"><b>Đã tạo '+r.keys.length+' key</b> · đơn '+esc(r.order)+' · '+esc(r.goi||'')+'</span></div>'
   +'<p class="muted" style="margin:0 0 8px">Tin nhắn đã được copy sẵn. Dán thẳng cho khách.</p>'
   +r.msgs.map((m,i)=>'<div class="msg" style="margin-bottom:7px">'+esc(m)+'</div><div class="btns" style="margin-bottom:10px"><button class="btn pri sm" style="flex:1" data-act="qsCopy" data-arg="'+i+'">'+ic('copy','sm')+' Copy tin nhắn</button><button class="btn sm" data-act="qsCopyKey" data-arg="'+i+'">'+ic('key','sm')+' Key</button></div>').join('')
   +(r.msgs.length>1?'<button class="btn big" data-act="qsCopyAll" style="margin-bottom:10px">'+ic('copy','sm')+' Copy tất cả '+r.msgs.length+' tin</button>':'')
   +'<div class="btns"><button class="btn pri" style="flex:1" data-act="qsAgain">'+ic('plus','sm')+' Tạo tiếp</button><button class="btn" data-act="go-close" data-arg="dh">Xem đơn</button></div>';
 }else{
  body='<div class="seg" style="margin-bottom:12px"><button class="'+(QS.game==='lc79'?'on':'')+'" data-act="qsGame" data-arg="lc79">LC79 · 2 bàn</button><button class="'+(QS.game==='sunwin'?'on':'')+'" data-act="qsGame" data-arg="sunwin">Sunwin · 1 bàn</button></div>'
   +'<label style="margin-top:0">Gói</label><div class="qs-pk">'+(l.length?l.map(p=>'<button class="pill '+(QS.pkg===p.id?'on':'')+'" data-act="qsPkg" data-arg="'+esc(p.id)+'">'+esc(p.name)+' · '+esc(p.price||'—')+'</button>').join(''):'<span class="muted">Chưa có gói cho loại key này</span>')+'</div>'
   +'<div class="row" style="margin-top:6px"><div><label>Tên khách</label><input id="qs_name" value="'+esc(QS.name)+'" placeholder="VD: Anh Tú" autocomplete="off" onkeydown="if(event.key===\'Enter\')document.getElementById(\'qs_go\').click()"></div>'
   +'<div><label>Số lượng</label><input id="qs_n" type="number" min="1" max="200" inputmode="numeric" value="'+esc(QS.n)+'"></div></div>'
   +'<label>Giá (trống = theo gói)</label><input id="qs_price" value="'+esc(QS.price)+'" placeholder="VD: 250K">'
   +'<button class="btn pri big" id="qs_go" style="margin-top:14px" data-act="qsGo">'+ic('bolt','sm')+' Tạo key &amp; copy tin nhắn</button>'
   +'<button class="btn" style="margin-top:8px;width:100%" data-act="go-close" data-arg="mk">Cần gói tự nhập / vĩnh viễn? Mở trang Bán key '+ic('next','xs')+'</button>';
 }
 modal('<div class="mh"><h2>Bán key nhanh</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div>'+body);
 const n=$('qs_name');if(n)n.focus();
}
async function qsCreate(){
 qsRead();
 if(!QS.pkg)return toast('Chọn gói thời hạn');
 const body={count:Math.max(1,Math.min(200,+QS.n||1)),name:(QS.name||'').trim(),price:(QS.price||'').trim(),game:QS.game,package_id:QS.pkg};
 const j=await post('/admin/api/keys',body);
 if(!j||!j.ok)return toast((j&&j.thong_bao)||'Không tạo được key');
 const pk=DB.pkgs.find(p=>p.id===QS.pkg),price=body.price||(pk&&pk.price)||'';
 const msgs=(j.tin_nhan_thanh_toan||[]).map(x=>fmtMsg(DB.tpls[DB.mk.tpl],{key:x.key,ten:body.name,gia:price,goi:j.goi,thoi_han:j.thoi_han,don_hang:j.don_hang}));
 QS.res={order:j.don_hang,goi:j.goi,keys:(j.tin_nhan_thanh_toan||[]).map(x=>x.key),msgs:msgs};
 DB.keysAt=0;DB.mk.game=QS.game;DB.mk.pkg=QS.pkg;
 qsDraw();
 copyText(msgs.join('\n\n'),msgs.length>1?'tất cả '+msgs.length+' tin':'tin nhắn');
}
/* Tìm nhanh: trang + key + khách */
const PAL={keys:[]};
function palette(){
 modal('<div class="mh"><h2>Tìm nhanh</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div><input id="pal" placeholder="Gõ tên trang, mã key, tên khách…" autocomplete="off" oninput="palFilter(this.value)" onkeydown="if(event.key===\'Enter\'){var b=document.querySelector(\'#palr .opt\');if(b)b.click();}"><div id="palr" style="margin-top:10px"></div>',true);
 palFilter('');$('pal').focus();
 if(!DB.keys.length||Date.now()-DB.keysAt>60000)api('/admin/api/keys').then(j=>{DB.keys=(j.keys||[]).filter(k=>k.loai!=='admin');DB.keysAt=Date.now();if($('pal'))palFilter($('pal').value);}).catch(()=>{});
}
function palFilter(q){q=(q||'').toLowerCase().trim();
 const pages=Object.keys(VIEWS).filter(k=>!q||[VIEWS[k].t,VIEWS[k].g,VIEWS[k].s].join(' ').toLowerCase().indexOf(q)>=0);
 const ks=q.length>=2?DB.keys.filter(k=>[k.key,k.ten,k.don_hang,k.goi,k.ghi_chu,k.by].join(' ').toLowerCase().indexOf(q)>=0).slice(0,8):[];PAL.keys=ks;
 const kh=ks.map((k,i)=>'<button class="opt" data-act="palKey" data-arg="'+i+'" style="width:100%;margin-bottom:6px"><b style="display:inline">'+ic('key','sm')+' '+esc(k.ten||'—')+' <span class="mono">'+esc(k.key)+'</span></b> <small>'+esc(k.trang_thai||'')+' · '+esc(k.goi||'')+' · '+esc(XOWN(k.by))+'</small></button>').join('');
 const pg=pages.map(k=>'<button class="opt" data-act="go-close" data-arg="'+k+'" style="width:100%;margin-bottom:6px">'+ic(VIEWS[k].i,'sm')+' <b style="display:inline">'+esc(VIEWS[k].t)+'</b> <small>'+esc(VIEWS[k].s)+'</small></button>').join('');
 $('palr').innerHTML=(ks.length?'<div class="grp" style="padding-left:0">KEY / KHÁCH</div>'+kh:'')+(pages.length?'<div class="grp" style="padding-left:0">TRANG</div>'+pg:'')||'<p class="muted">Không thấy kết quả</p>';}
/* Hàng đợi việc cần làm */
function setBadges(){const od=DB.orders||[];
 DB.nb={dh:od.filter(o=>o.trang_thai!=='đã giao'||(String(o.by||'').startsWith('ctv:')&&o.bill&&!o.bill_ok)).length,kl:((DB.ins&&DB.ins.gia_han)||[]).length};drawNav();}
function buildTasks(ov,ins,pays,orders){
 const T=[];
 (ov.ban||[]).forEach(b=>{if(b.loi)T.push({lv:'bad',i:'alert',t:'Bàn '+b.ten+' đang lỗi nguồn',s:String(b.loi).slice(0,100),b:['Xem bàn','go',b.code]});});
 pays.forEach(p=>T.push({lv:'warn',i:'wallet',t:'CTV '+p.ctv+' báo đã nộp '+num(p.so_tien_k)+'K',s:'Mã '+p.ma+' · kiểm tra tiền đã về rồi duyệt',b:['Xử lý','go','ctv']}));
 const bills=orders.filter(o=>String(o.by||'').startsWith('ctv:')&&o.bill&&!o.bill_ok);
 if(bills.length)T.push({lv:'warn',i:'receipt',t:bills.length+' bill CTV chưa duyệt',s:'Đối chiếu bill rồi bấm Duyệt bill',b:['Duyệt bill','go','dh']});
 const und=orders.filter(o=>o.trang_thai!=='đã giao');
 if(und.length)T.push({lv:'info',i:'clock',t:und.length+' đơn chưa đánh dấu đã giao',s:'Giao key xong nhớ bấm Đã giao',b:['Mở đơn','go','dh']});
 ((ins&&ins.canh_bao)||[]).forEach(x=>{if(pays.length&&/thanh to|phiếu/i.test(x.text||''))return;T.push({lv:x.muc==='bad'?'bad':x.muc==='warn'?'warn':'info',i:x.muc==='bad'||x.muc==='warn'?'alert':'info',t:x.text,b:['Xem','go',x.go||'ov']});});
 const rn=(ins&&ins.gia_han)||[];
 rn.slice(0,4).forEach((r,i)=>T.push({lv:'info',i:'clock',t:r.khach+' — '+(r.trang_thai==='hết hạn'?'đã hết hạn':'còn '+Math.max(0,Math.round(num(r.gio_con)))+'h'),s:r.key,b:['Copy lời nhắn','renew',i]}));
 if(rn.length>4)T.push({lv:'info',i:'clock',t:'+'+(rn.length-4)+' key khác cần gia hạn',b:['Xem danh sách','go','kl']});
 const w={bad:0,warn:1,info:2};return T.sort((a,b)=>w[a.lv]-w[b.lv]);
}
function taskCard(T){
 const n=T.filter(t=>t.lv!=='info').length;
 return '<div class="card"><div class="card-h"><span class="hi">'+ic('check','sm')+'</span><h2 class="sp">Việc cần làm</h2><span class="tag '+(n?'exp':'act')+'">'+(T.length?T.length+' việc':'đã xong hết')+'</span></div>'
  +(T.length?T.map(t=>'<div class="task '+t.lv+'"><span class="ti">'+ic(t.i,'sm')+'</span><div class="tt"><b>'+esc(t.t)+'</b>'+(t.s?'<small>'+esc(t.s)+'</small>':'')+'</div><button class="btn sm'+(t.lv==='bad'?' bad':t.lv==='warn'?' pri':'')+'" data-act="'+t.b[1]+'" data-arg="'+esc(t.b[2])+'">'+esc(t.b[0])+'</button></div>').join('')
   :'<p class="okline" style="margin:4px 0">'+ic('check','sm')+' Không có việc tồn đọng. Mọi thứ đang ổn.</p>')+'</div>';
}
function qaBar(){const np=DB.pays.length,nd=(DB.nb||{}).dh||0;
 return '<div class="qa">'
  +'<button class="qa-b pri" data-act="qs">'+ic('plus')+'<b>Bán key nhanh</b><small>Tạo + copy tin nhắn · phím N</small></button>'
  +'<button class="qa-b" data-act="go" data-arg="ctv">'+ic('wallet')+'<b>Duyệt thanh toán</b><small>'+(np?np+' phiếu đang chờ':'không có phiếu chờ')+'</small></button>'
  +'<button class="qa-b" data-act="go" data-arg="dh">'+ic('receipt')+'<b>Đơn hàng</b><small>'+(nd?nd+' đơn cần xử lý':'đã xử lý hết')+'</small></button>'
  +'<button class="qa-b" data-act="palette">'+ic('search')+'<b>Tìm key / khách</b><small>Phím / hoặc Ctrl K</small></button></div>';
}

/* ─────────── 6. TỔNG QUAN ─────────── */
function bars(arr,fmt){const mx=Math.max(1,...arr.map(x=>num(x[1])));
 return '<div class="bars">'+arr.map((x,i)=>{
  const h=Math.round(num(x[1])/mx*82);
  return '<div><b>'+(num(x[1])?(fmt?fmt(x[1]):num(x[1])):'')+'</b><i style="height:'+Math.max(2,h)+'%"></i><span>'+esc(String(x[0]).slice(-2))+'</span></div>';
 }).join('')+'</div>';}
function heat(arr){const mx=Math.max(1,...arr.map(num));
 return '<div class="heat">'+arr.map((v,i)=>'<i title="'+i+'h · '+v+' key" style="height:'+Math.max(5,Math.round(num(v)/mx*100))+'%;opacity:'+(num(v)?0.35+0.65*num(v)/mx:0.18)+'"></i>').join('')+'</div>'
  +'<div class="hl">'+arr.map((v,i)=>'<span>'+(i%3===0?i:'')+'</span>').join('')+'</div>';}
function spark(arr){const mx=Math.max(1,...arr.map(x=>num(x[1])));
 return '<div class="spark">'+arr.map((x,i)=>'<i'+(i===arr.length-1?' class="hi"':'')+' style="height:'+Math.max(3,Math.round(num(x[1])/mx*100))+'%" title="'+esc(x[0])+': '+XM(x[1])+'"></i>').join('')+'</div>';}
function ring(p,cls){return '<div class="ring" style="--pv:'+Math.max(0,Math.min(100,num(p)))+';--rc:var(--'+(cls||'ok')+')"><b>'+Math.round(num(p))+'%</b></div>';}
function barline(rows){
 return rows.map(r=>'<div style="margin-bottom:10px"><div style="display:flex;gap:8px;font-size:12.5px;align-items:baseline"><b class="sp" style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">'+esc(r[0])+'</b><span class="muted nowrap">'+r[1]+'</span></div>'
  +'<div class="pgb" style="margin-top:5px"><i style="width:'+Math.max(2,Math.min(100,num(r[2])))+'%"></i></div></div>').join('');
}
function analysisCard(b){
 const pt=b.phan_tich||{},bt=(pt.backtest||{}).ty_le;
 const side=pt.du_doan||b.du_doan_tiep;
 const code=esc(b.code),live=!b.loi;
 return '<div class="card"><div class="card-h"><span class="hi">'+ic(b.game==='sunwin'?'sw':'dice','sm')+'</span><h2 class="sp">'+esc(b.ten)+'</h2>'
 +'<span class="tag '+(live?'act':'ban')+'">'+(live?'LIVE':'lỗi nguồn')+'</span></div>'
 +'<div style="display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin-bottom:10px">'+ring(num(b.ty_le_thang),num(b.ty_le_thang)>=55?'ok':'warn')
 +'<div style="flex:1;min-width:130px">'
 +'<div class="muted" style="font-size:11px;font-weight:800;letter-spacing:.06em">PHIÊN TIẾP THEO</div>'
 +'<div style="margin-top:3px">'+(side?'<span class="tag '+(side==='TAI'?'tai':'xiu')+' lg">'+SIDE(side)+(pt.do_tin_cay?' · '+Math.round(num(pt.do_tin_cay)*100)+'%':'')+'</span>':'<span class="tag exp lg">CHƯA ĐỦ CƠ SỞ</span>')+'</div>'
 +'<div class="muted" style="margin-top:6px">Phiên #'+esc(b.phien_hien_tai||'—')+' · '+num(b.luoi_ms)+'ms · '+num(b.thang)+' thắng / '+num(b.thua)+' thua</div>'
 +'</div></div>'
 +'<dl class="dl" style="border-top:1px solid var(--line);padding-top:9px">'
 +'<dt>Nhịp đang đọc</dt><dd>'+(pt.nhip?esc(pt.nhip):'—')+'</dd>'
 +'<dt>Mức rõ</dt><dd>'+(pt.muc?esc(pt.muc):'—')+(pt.do_thuan!=null?' · luật ăn '+Math.round(num(pt.do_thuan)*100)+'%':'')+'</dd>'
 +'<dt>Backtest tự chấm</dt><dd style="color:var(--'+(bt==null?'tx2':bt>=55?'ok':bt<50?'bad':'warn')+')">'+(bt==null?'—':bt+'%')+'</dd>'
 +'</dl>'
 +'<button class="btn sm" style="margin-top:10px" data-act="go" data-arg="'+code+'">'+ic('chart','sm')+' Xem phân tích đầy đủ '+ic('next','xs')+'</button></div>';
}

async function vOverview(){
 const ov=await api('/admin/api/overview');
 let ins=null;try{ins=await api('/admin/api/insights');}catch(e){ins=null;}
 DB.ov=ov;DB.ins=ins;
  let pr0={cho_duyet:[]},od0=[];try{pr0=await api('/admin/api/pays');}catch(e){}try{od0=(await api('/admin/api/orders')).don_hang||[];}catch(e){}
  DB.pays=pr0.cho_duyet||[];DB.orders=od0;setBadges();
  const tasks=buildTasks(ov,ins,DB.pays,od0);
 const a=ov.key_admin_console||{},ban=ov.ban||[];
 const apicalls=num(ov.luot_goi_hu)+num(ov.luot_goi_md5)+num(ov.luot_goi_sunwin);
 const d14=(ins&&ins.doanh_thu_14)||[];
 const g7=ins?num(ins.doanh_thu_7d_k)-num(ins.doanh_thu_7d_truoc_k):0;
 const p7=(ins&&num(ins.doanh_thu_7d_truoc_k))?Math.round(g7/num(ins.doanh_thu_7d_truoc_k)*100):null;
 const alerts=(ins&&ins.canh_bao)||[];

 $('v').innerHTML=
 qaBar()+taskCard(tasks)
  +'<div class="hero"><div class="hrow"><div><div class="lbl">DOANH THU HÔM NAY · '+num(ins&&ins.key_hom_nay)+' KEY</div><div class="hv">'+XM(ins?ins.doanh_thu_hom_nay_k:0)+'</div>'
 +'<span class="bdg">'+ic('chart','xs')+' 7 ngày '+XM(ins?ins.doanh_thu_7d_k:0)+(p7===null?'':' · '+(g7>=0?'+':'')+p7+'%')+'</span></div>'
 +'<div style="flex:1;min-width:160px"><div class="lbl" style="margin-bottom:4px">DOANH THU 14 NGÀY</div>'+spark(d14)+'</div></div></div>'
 +'<div class="kgrid">'
 +'<div class="kpi"><div class="kl">'+ic('check','xs')+'Tỷ lệ kích hoạt</div><b>'+pct(ins?ins.ty_le_kich_hoat:0)+'</b><small>key đã dùng thử</small></div>'
 +'<div class="kpi ok"><div class="kl">'+ic('key','xs')+'Key đang chạy</div><b>'+num(ov.dang_hoat_dong)+'</b><small>trên tổng '+num(ov.so_key)+' key</small></div>'
 +'<div class="kpi wn"><div class="kl">'+ic('clock','xs')+'Cần gia hạn</div><b>'+((ins&&ins.gia_han)?ins.gia_han.length:0)+'</b><small>sắp / vừa hết hạn</small></div>'
 +'<div class="kpi bl"><div class="kl">'+ic('bolt','xs')+'Lượt gọi API</div><b>'+apicalls.toLocaleString('vi-VN')+'</b><small>Hũ '+num(ov.luot_goi_hu)+' · MD5 '+num(ov.luot_goi_md5)+' · SW '+num(ov.luot_goi_sunwin)+'</small></div>'
 +'<div class="kpi"><div class="kl">'+ic('shield','xs')+'Cộng tác viên</div><b>'+num(ov.so_ctv)+'</b><small>'+num(ov.so_don_hang)+' đơn đã tạo</small></div>'
 +'<div class="kpi ok"><div class="kl">'+ic('wallet','xs')+'Doanh thu ước</div><b>'+XM(ov.doanh_thu_k)+'</b><small>theo giá đã bán</small></div>'
 +'<div class="kpi"><div class="kl">'+ic('box','xs')+'Tổng key</div><b>'+num(ov.so_key)+'</b><small>'+num(ov.het_han)+' hết hạn</small></div>'
 +'<div class="kpi '+(ov.gist_backup?'ok':'wn')+'"><div class="kl">'+ic('save','xs')+'Sao lưu Gist</div><b>'+(ov.gist_backup?'BẬT':'TẮT')+'</b><small>'+(ov.gist_backup?'an toàn khi redeploy':'nên bật ngay')+'</small></div>'
 +'</div>'
 +'<div class="card"><div class="card-h"><span class="hi">'+ic('spark','sm')+'</span><h2 class="sp">Bàn cược · tự động phân tích</h2><span class="muted">engine tự dự đoán mỗi phiên · tự chấm lại</span></div>'
 +'<div class="grid g3">'+ban.map(analysisCard).join('')+'</div></div>'
 +'<div class="grid g2"><div class="card"><div class="card-h"><h2 class="sp">Doanh thu 14 ngày</h2><span class="muted">'+XM(ins?ins.doanh_thu_7d_k:0)+' / 7 ngày</span></div>'+bars((ins?ins.doanh_thu_14:[]).map(x=>[x[0],x[1]]),XM)+'</div>'
 +'<div class="card"><div class="card-h"><h2 class="sp">Key tạo 14 ngày</h2><span class="muted">'+num(ov.key_theo_ngay?ov.key_theo_ngay.reduce((s,x)=>s+num(x[1]),0):0)+' key</span></div>'+bars(d14.map(x=>[x[0],x[2]]))+'</div></div>'
 +(ins&&ins.top_chu&&ins.top_chu.length?'<div class="card"><div class="card-h"><span class="hi">'+ic('users','sm')+'</span><h2 class="sp">Người bán tốt nhất · 7 ngày</h2></div>'
   +barline(ins.top_chu.map(o=>{const mx=Math.max(1,...ins.top_chu.map(z=>num(z.doanh_thu_7d_k)||num(z.doanh_thu_k)));
    return [o.ten+' · '+XOWN(o.by),'<b>'+XM(o.doanh_thu_7d_k)+'</b> · '+num(o.key_7d)+' key',Math.round((num(o.doanh_thu_7d_k)||num(o.doanh_thu_k))/mx*100)];}))+'</div>':'')
 +(ins&&ins.theo_goi&&ins.theo_goi.length?'<div class="card"><div class="card-h"><span class="hi">'+ic('box','sm')+'</span><h2 class="sp">Gói bán chạy</h2></div>'
   +barline(ins.theo_goi.slice(0,8).map(p=>{const mx=Math.max(1,...ins.theo_goi.map(z=>num(z.doanh_thu_k)));
    return [p.goi,num(p.so_key)+' key · <b>'+XM(p.doanh_thu_k)+'</b>',Math.round(num(p.doanh_thu_k)/mx*100)];}))+'</div>':'')
 +'<div class="grid g2"><div class="card"><div class="card-h"><h2 class="sp">Giờ vàng tạo key</h2><span class="muted">0h → 23h</span></div>'+(ins?heat(ins.theo_gio||[]):'<p class="muted">—</p>')+'</div>'
 +'<div class="card"><div class="card-h"><span class="hi">'+ic('gear','sm')+'</span><h2 class="sp">Hệ thống</h2><span class="tag '+(ov.gist_backup?'act':'exp')+'">'+(ov.gist_backup?'Gist bật':'Gist tắt')+'</span></div>'
 +'<p class="muted" style="margin-bottom:4px">Token API quản trị (dùng cho /api/&lt;token&gt;/…):</p>'
 +'<p class="mono" style="word-break:break-all;font-size:12px;margin-bottom:10px">'+esc(a.token||'—')+'</p>'
 +'<div class="btns"><button class="btn sm" data-act="copyraw" data-arg="'+esc(a.token||'')+'">'+ic('copy','sm')+' Copy token</button>'
 +'<button class="btn sm" data-act="copyraw" data-arg="'+esc(a.key||'')+'">'+ic('key','sm')+' Copy key admin</button>'
 +'<button class="btn sm" data-act="go" data-arg="hd">'+ic('book','sm')+' Endpoint</button></div></div></div>'
 +(ins&&ins.gia_han&&ins.gia_han.length?'<div class="card"><div class="card-h"><span class="hi">'+ic('clock','sm')+'</span><h2 class="sp">Cơ hội gia hạn</h2><span class="tag exp">'+(ins.gia_han||[]).length+' key</span></div>'
   +ins.gia_han.slice(0,10).map((r,i)=>'<div class="evr"><div class="ei">'+ic('clock','sm')+'</div><div class="sp" style="min-width:0"><div class="b">'+esc(r.khach)+' <span class="muted">'+esc(XOWN(r.by))+'</span></div><div class="muted mono">'+esc(r.key)+'</div></div>'
   +'<span class="tag '+(r.trang_thai==='hết hạn'?'ban':'exp')+'">'+(r.trang_thai==='hết hạn'?'đã hết':'còn '+Math.max(0,Math.round(num(r.gio_con)))+'h')+'</span>'
   +'<button class="btn sm" data-act="renew" data-arg="'+i+'">'+ic('copy','sm')+' Copy lời nhắn</button></div>').join('')+'</div>':'')
 +(ins&&ins.ngu_dong&&ins.ngu_dong.length?'<div class="card"><div class="card-h"><span class="hi">'+ic('users','sm')+'</span><h2 class="sp">Khách ngủ đông</h2><span class="muted">còn hạn nhưng lâu không dùng</span></div>'
   +ins.ngu_dong.slice(0,8).map(r=>'<div class="evr"><div class="ei">'+ic('users','sm')+'</div><div class="sp" style="min-width:0"><div class="b">'+esc(r.khach)+' <span class="muted">'+esc(XOWN(r.by))+'</span></div><div class="muted mono">'+esc(r.key)+'</div></div>'
   +'<span class="tag exp">'+(r.tung_goi?'im '+num(r.ngay_im)+' ngày':'chưa gọi API')+'</span></div>').join('')+'</div>':'');

 every(25000,()=>{if(CUR==='ov')vOverview().catch(()=>{});});
 setAuto(true);
}
function renewMsg(r){const t=r.trang_thai==='hết hạn'?'đã hết hạn':'sắp hết hạn (còn ~'+Math.max(1,Math.round(num(r.gio_con)))+' giờ)';
 return 'Chào '+r.khach+', key '+r.key+' của bạn '+t+'. Muốn gia hạn nhắn mình nhé'+(DB.set.support?' · '+DB.set.support:'');}

/* ─────────── 7. BÁN KEY ─────────── */
function secPkg(p){return num(p.days)*24+num(p.hours);}
function stepHead(n,title,note){const badge=(String(n).length>2)?n:'<span style="font-size:12px;font-weight:900">'+n+'</span>';return '<div class="card-h"><span class="hi">'+badge+'</span><h2 class="sp">'+title+'</h2>'+(note?'<span class="muted">'+note+'</span>':'')+'</div>';}
function vCreate(){
 const all=DB.pkgs.slice().sort((a,b)=>(secPkg(a)||1e9)-(secPkg(b)||1e9));
 const game=DB.mk.game==='sunwin'?'sunwin':'lc79';
 if(DB.mk.pkg&&DB.mk.pkg!=='_c'&&DB.mk.pkg!=='_p'&&!all.some(p=>p.id===DB.mk.pkg&&((p.game||'all')===game||(p.game||'all')==='all')))DB.mk.pkg='';
 const list=all.filter(p=>(p.game||'all')===game||(p.game||'all')==='all');
 if(!DB.mk.pkg&&list.length)DB.mk.pkg=list[0].id;
 const mk=DB.mk,hasPerm=list.some(p=>secPkg(p)===0);
 $('v').innerHTML='<div class="split" id="mkgrid">'
 +'<div>'
 +'<div class="card">'+stepHead('1','Loại key','bước 1 / 3')
 +'<div class="opts">'
 +'<button class="opt '+(game==='lc79'?'on':'')+'" data-act="mkGame" data-arg="lc79"><b>'+ic('dice','sm')+' KEY LC79</b><small>1 key dùng chung 2 bàn: Hũ + MD5</small></button>'
 +'<button class="opt '+(game==='sunwin'?'on':'')+'" data-act="mkGame" data-arg="sunwin"><b>'+ic('sw','sm')+' KEY SUNWIN</b><small>1 key chỉ mở bàn Sunwin</small></button></div>'
 +'<div class="pills" style="margin-top:10px">'+(game==='lc79'
   ?'<span class="tag act">'+ic('check','xs')+' /hu mở</span><span class="tag act">'+ic('check','xs')+' /md5 mở</span><span class="tag ban">'+ic('lock','xs')+' /sunwin chặn</span>'
   :'<span class="tag sw">'+ic('check','xs')+' /sunwin mở</span><span class="tag ban">'+ic('lock','xs')+' /hu · /md5 chặn</span>')+'</div>'
 +'<p class="muted" style="margin:10px 0 0">Mỗi game một loại key riêng, không dùng chéo. Sai bàn trả lỗi 403 wrong_game.</p></div>'
 +'<div class="card">'+stepHead('2','Thời hạn','bước 2 / 3')
 +'<p class="muted">Hạn tính từ lúc khách kích hoạt key.</p><div class="opts">'
 +list.map(p=>'<button class="opt '+(mk.pkg===p.id?'on':'')+'" data-act="mkPkg" data-arg="'+esc(p.id)+'"><b>'+esc(p.name)+'</b><small>'+esc(p.thoi_han)+' · '+esc(p.price||'chưa đặt giá')+' · '+esc(KSHORT[p.game]||'')+'</small></button>').join('')
 +(hasPerm?'':'<button class="opt '+(mk.perm?'on':'')+'" data-act="mkPkg" data-arg="_p"><b>Vĩnh viễn</b><small>không hết hạn</small></button>')
 +'<button class="opt '+(mk.pkg==='_c'?'on':'')+'" data-act="mkPkg" data-arg="_c"><b>Tự nhập</b><small>theo ngày / giờ</small></button></div>'
 +'<div id="custbox" class="'+(mk.pkg==='_c'?'':'hide')+'"><div class="row"><div><label>Số ngày</label><input id="o_days" type="number" min="0" inputmode="numeric" value="'+esc(mk.days)+'" placeholder="0"></div>'
 +'<div><label>Số giờ</label><input id="o_hours" type="number" min="0" inputmode="numeric" value="'+esc(mk.hours)+'" placeholder="0"></div></div>'
 +'<div class="pills" style="margin-top:9px">'+[['1 giờ',0,1],['3 giờ',0,3],['6 giờ',0,6],['12 giờ',0,12],['1 ngày',1,0],['3 ngày',3,0],['7 ngày',7,0],['30 ngày',30,0]]
   .map(q=>'<button class="pill" data-act="mkQuick" data-arg="'+q[1]+':'+q[2]+'">'+q[0]+'</button>').join('')+'</div></div></div>'
 +'<div class="card">'+stepHead('3','Thông tin khách','bước 3 / 3')
 +'<div class="row"><div><label>Số lượng key</label><input id="o_n" type="number" value="1" min="1" max="200" inputmode="numeric"></div>'
 +'<div><label>Tên khách</label><input id="o_name" placeholder="VD: Anh Tú"></div></div>'
 +'<div class="row"><div><label>Giá (trống = theo gói)</label><input id="o_price" placeholder="VD: 250K"></div>'
 +'<div><label>Tiền tố key</label><input id="o_pre" maxlength="6" placeholder="'+esc(DB.set.default_prefix||'PAXU')+'"></div></div>'
 +'<label>Ghi chú</label><input id="o_note" placeholder="Tuỳ chọn">'
 +'<button class="btn pri big" style="margin-top:14px" data-act="mkGo">'+ic('plus','sm')+' Tạo KEY '+(game==='sunwin'?'SUNWIN':'LC79')+' &amp; lấy tin nhắn</button></div>'
 +'<div class="card">'+stepHead(ic('wallet','sm'),'Sửa giá gói nhanh','tick "sync" để đổi cả key chưa kích hoạt')
 +all.map(p=>'<div style="display:flex;gap:7px;align-items:center;margin-bottom:8px"><span class="sp" style="font-size:12.5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">'+esc(p.name)+'</span>'
   +'<input id="qp_'+esc(p.id)+'" value="'+esc(p.price||'')+'" style="width:96px;padding:7px 9px" placeholder="giá">'
   +'<label style="display:flex;gap:4px;align-items:center;margin:0;font-size:11px;text-transform:none;letter-spacing:0;color:var(--tx2)"><input type="checkbox" id="qs_'+esc(p.id)+'" checked style="width:auto">sync</label>'
   +'<button class="btn sm pri" data-act="qPrice" data-arg="'+esc(p.id)+'">Lưu</button></div>').join('')+'</div>'
 +'</div>'
 +'<div id="mkres" class="aside-sticky">'+mkResult()+'</div></div>';
}
function mkResult(){
 const r=DB.mk.res;
 if(!r)return '<div class="card"><div class="card-h"><span class="hi">'+ic('msg','sm')+'</span><h2>Kết quả</h2></div><p class="muted">Tạo key xong, tin nhắn gửi khách sẽ hiện ở đây. Bấm là copy được luôn.</p></div>';
 DB.mk.msgs=r.msgs||[];
 return '<div class="card"><div class="card-h"><span class="hi">'+ic('check','sm')+'</span><h2 class="sp">Đơn '+esc(r.order)+'</h2><span class="tag act">'+r.keys.length+' key</span><span class="tag '+kcls(r.game)+'">'+esc(KLABEL[r.game]||'')+'</span></div>'
 +'<label style="margin-top:0">Mẫu tin nhắn</label><div class="pills" style="margin-bottom:10px">'+Object.keys(DB.tpls).map(k=>
   '<button class="pill '+(DB.mk.tpl===k?'on':'')+'" data-act="mkTpl" data-arg="'+esc(k)+'">'+esc(DB.tnames[k]||k)+'</button>').join('')+'</div>'
 +DB.mk.msgs.map((m,i)=>'<div class="msg" style="margin-bottom:7px">'+esc(m)+'</div><div class="btns" style="margin-bottom:10px">'
   +'<button class="btn pri sm" style="flex:1" data-act="copyMsg" data-arg="'+i+'">'+ic('copy','sm')+' Copy tin nhắn</button>'
   +'<button class="btn sm" data-act="copyMsgKey" data-arg="'+i+'">'+ic('key','sm')+' Key</button></div>').join('')
 +(DB.mk.msgs.length>1?'<button class="btn big" data-act="copyAll">'+ic('copy','sm')+' Copy tất cả '+DB.mk.msgs.length+' tin</button>':'')+'</div>';
}

/* ─────────── 8. DANH SÁCH KEY ─────────── */
function keyFilter(){
 const f=DB.kf,q=(f.q||'').toLowerCase().trim();
 let L=(DB.keys||[]).filter(k=>
   (f.st==='all'||k.trang_thai===f.st) &&
   (f.game==='all'||(f.game==='legacy'?(k.game||'all')==='all':(k.game||'all')===f.game)) &&
   (f.by==='all'||(f.by==='admin'?!String(k.by||'').startsWith('ctv:'):String(k.by||'').startsWith('ctv:'))) &&
   (!q||[k.key,k.ten,k.don_hang,k.goi,k.ghi_chu,k.by].join(' ').toLowerCase().indexOf(q)>=0));
 if(f.sort==='old')L=L.slice().reverse();
 if(f.sort==='calls')L=L.slice().sort((a,b)=>(num(b.luot_goi_hu)+num(b.luot_goi_md5)+num(b.luot_goi_sunwin))-(num(a.luot_goi_hu)+num(a.luot_goi_md5)+num(a.luot_goi_sunwin)));
 return L;
}
async function vKeys(force){
 if(force||!DB.keys.length||Date.now()-DB.keysAt>60000){const j=await api('/admin/api/keys');DB.keys=(j.keys||[]).filter(k=>k.loai!=='admin');DB.keysAt=Date.now();}
 const L=keyFilter();DB.kv=L;
 const vis=L.slice(0,DB.page);const f=DB.kf;
 const seg=(act,cur,items)=>'<div class="seg">'+items.map(x=>'<button class="'+(cur===x[0]?'on':'')+'" data-act="'+act+'" data-arg="'+x[0]+'">'+x[1]+'</button>').join('')+'</div>';
 $('v').innerHTML=
 '<div class="card tight">'
 +'<input id="ks" placeholder="Tìm key, tên khách, đơn, CTV…" value="'+esc(f.q)+'" oninput="kfq(this.value)">'
 +'<div class="fgroup"><span class="flabel">Trạng thái</span>'+seg('kSt',f.st,[['all','Tất cả'],['hoạt động','Hoạt động'],['chưa kích hoạt','Chưa kích hoạt'],['hết hạn','Hết hạn'],['khóa','Khóa']])+'</div>'
 +'<div class="fgroup"><span class="flabel">Nguồn</span>'+seg('kBy',f.by,[['all','Mọi nguồn'],['admin','Admin'],['ctv','CTV']])+'</div>'
 +'<div class="fgroup"><span class="flabel">Loại key</span>'+seg('kGame',f.game,[['all','Mọi loại'],['lc79','LC79 · 2 bàn'],['sunwin','Sunwin · 1 bàn'],['legacy','Key cũ (all)']])+'</div>'
 +'<div class="fgroup"><span class="flabel">Sắp xếp</span>'+seg('kSort',f.sort,[['new','Mới nhất'],['old','Cũ nhất'],['calls','Gọi nhiều']])
   +'<span class="sp"></span><a class="btn sm" href="/admin/api/export.csv">'+ic('download','sm')+' CSV</a><span class="muted">'+L.length+' key khớp bộ lọc</span></div></div>'
 +'<div id="bk"></div><div id="klist"></div>';
 renderKeyList(vis,L);
}
function renderKeyList(vis,L){
 const bk=$('bk'),kl=$('klist');if(!bk||!kl)return;
 bk.innerHTML=DB.sel.size
  ?'<div class="bulkbar"><b>'+DB.sel.size+' đã chọn</b><button class="btn sm" data-act="bulkCopy">'+ic('copy','sm')+' Copy</button>'
   +'<button class="btn sm bad" data-act="bulk" data-arg="ban">'+ic('lock','sm')+' Khoá</button>'
   +'<button class="btn sm ok" data-act="bulk" data-arg="active">'+ic('unlock','sm')+' Mở</button>'
   +'<button class="btn sm bad" data-act="bulk" data-arg="delete">'+ic('trash','sm')+' Xoá</button>'
   +'<button class="btn sm" data-act="bulkClear">Bỏ chọn</button></div>'
  :(L.length?'<div style="margin-bottom:8px"><button class="btn sm" data-act="selAll">Chọn tất cả '+L.length+' key đang lọc</button></div>':'');
 kl.innerHTML=vis.map(k=>{
  const i=DB.kv.indexOf(k);
  return '<div class="li"><input type="checkbox" class="ck" '+(DB.sel.has(k.id)?'checked':'')+' data-act="sel" data-arg="'+i+'">'
  +'<div class="li-main"><div class="li-top"><span class="k">'+esc(k.key)+'</span>'
  +'<span class="tag '+pill(k.trang_thai)+'">'+esc(k.trang_thai)+'</span><span class="tag '+kcls(k.game)+'">'+esc(KSHORT[k.game]||k.game)+'</span>'
  +(String(k.by||'').startsWith('ctv:')?'<span class="tag idle">CTV '+esc(String(k.by).slice(4))+'</span>':'')+'</div>'
  +'<div class="li-meta"><span>'+esc(k.ten||'Khách lẻ')+'</span><span>'+esc(k.goi||'—')+' · '+esc(k.thoi_han)+'</span><span>'+esc(k.gia||'')+'</span></div>'
  +'<div class="li-meta"><span>Hạn: <b>'+(k.da_kich_hoat?(dfmt(k.ngay_het_han)==='—'?'Vĩnh viễn':dfmt(k.ngay_het_han)):'chưa kích hoạt')+'</b></span>'
  +'<span>Gọi: <b>'+num(k.luot_goi_hu)+'</b> Hũ · <b>'+num(k.luot_goi_md5)+'</b> MD5 · <b>'+num(k.luot_goi_sunwin)+'</b> SW</span>'
  +'<span>'+num((k.thiet_bi||[]).length)+' thiết bị</span></div></div>'
  +'<div class="btns"><button class="btn sm pri" data-act="kMsg" data-arg="'+i+'">'+ic('msg','sm')+' Tin nhắn</button>'
  +'<button class="btn sm" data-act="kEdit" data-arg="'+i+'">'+ic('edit','sm')+'</button>'
  +(k.trang_thai==='khóa'
    ?'<button class="btn sm ok" data-act="kAct" data-arg="'+i+':active">'+ic('unlock','sm')+'</button>'
    :'<button class="btn sm bad" data-act="kAct" data-arg="'+i+':banned">'+ic('lock','sm')+'</button>')+'</div></div>';
 }).join('')||'<div class="card muted" style="text-align:center">Không có key nào khớp bộ lọc</div>';
 if(L.length>vis.length){const b=document.createElement('button');b.className='btn big';b.style.marginTop='6px';b.textContent='Xem thêm '+(L.length-vis.length)+' key';
  b.onclick=()=>{DB.page+=40;DB.kv=L;renderKeyList(L.slice(0,DB.page),L);};kl.appendChild(b);}
}

/* ─────────── 9. ĐƠN HÀNG ─────────── */
async function vOrders(){
 const j=await api('/admin/api/orders');DB.orders=j.don_hang||[];
 const stat=(k,v,cls)=>'<div class="kpi '+(cls||'')+'"><div class="kl">'+k+'</div><b>'+v+'</b></div>';
 $('v').innerHTML='<div class="kgrid">'
 +stat(ic('receipt','xs')+'Tổng đơn',DB.orders.length)
 +stat(ic('check','xs')+'Đã giao',DB.orders.filter(o=>o.trang_thai==='đã giao').length,'ok')
 +stat(ic('clock','xs')+'Đơn mới',DB.orders.filter(o=>o.trang_thai!=='đã giao').length,'wn')
 +stat(ic('wallet','xs')+'Giá trị ước',XM(DB.orders.reduce((s,o)=>s+num(_moneyK(o.price)),0)))
 +'</div>'
 +(DB.orders.length?DB.orders.map((o,i)=>{
  const keys=(o.keys||[]);
  return '<div class="li"><div class="li-main"><div class="li-top"><span class="k">'+esc(o.id)+'</span>'
  +'<span class="tag '+(o.trang_thai==='đã giao'?'act':'idle')+'">'+esc(o.trang_thai)+'</span>'
  +(String(o.by||'').startsWith('ctv:')?'<span class="tag idle">CTV '+esc(String(o.by).slice(4))+'</span>':'')
  +'<span class="muted" style="margin-left:auto">'+dfmt(o.ngay_tao)+'</span></div>'
  +'<div class="li-meta"><span><b>'+esc(o.khach)+'</b></span><span>'+esc(o.package)+'</span><span>'+esc(o.price||'')+'</span><span>'+keys.length+' key</span>'
  +'<span>'+esc(o.thoi_han||'')+'</span>'+(o.bill?'<span>Bill '+(o.bill_ok?'<b style="color:var(--ok)">OK</b>':'<b style="color:var(--warn)">chưa duyệt</b>')+': '+esc(String(o.bill).slice(0,26))+'</span>':'')+'</div>'
  +'<div class="li-meta" style="flex-direction:column;align-items:flex-start;gap:3px">'+keys.map(k=>'<span class="mono">'+esc(k)+' · '+(o.trang_thai_thuc||{})[k]+'</span>').join('')+'</div></div>'
  +'<div class="btns">'
  +(o.trang_thai!=='đã giao'?'<button class="btn sm ok" data-act="ordAct" data-arg="'+i+':status">'+ic('check','sm')+' Đã giao</button>':'')
  +(String(o.by||'').startsWith('ctv:')&&o.bill&&!o.bill_ok?'<button class="btn sm pri" data-act="ordAct" data-arg="'+i+':bill">'+ic('check','sm')+' Duyệt bill</button>':'')
  +'<button class="btn sm" data-act="ordCopy" data-arg="'+i+'">'+ic('copy','sm')+' Key</button>'
  +'<button class="btn sm bad" data-act="ordAct" data-arg="'+i+':delete">'+ic('trash','sm')+'</button></div></div>';
 }).join(''):'<div class="card muted" style="text-align:center">Chưa có đơn hàng</div>');
}
function _moneyK(s){return num(String(s||'').toLowerCase().replace('k','').replace(/[.,]/g,''));}

/* ─────────── 10. KHÁCH HÀNG ─────────── */
async function vCustomers(){
 const j=await api('/admin/api/customers');DB.cust=j.khach||[];
 const f=DB.kfq,q=(f.q||'').toLowerCase().trim();
 const own=['all'].concat(j.chu||[]);
 const tags=['all','VIP','sắp hết hạn','ngủ đông','cần chăm sóc','khách quay lại'];
 const L=DB.cust.filter(c=>(f.by==='all'||c.owner===f.by)&&(f.tag==='all'||(c.nhan||[]).indexOf(f.tag)>=0)
  &&(!q||(c.khach+' '+c.owner+' '+(c.keys||[]).map(k=>k.key).join(' ')+' '+(c.thiet_bi||[]).map(d=>d.mo_ta).join(' ')).toLowerCase().indexOf(q)>=0));
 DB.custv=L;
 $('v').innerHTML='<div class="card tight"><input id="khq" placeholder="Tìm tên khách, key, thiết bị, CTV…" value="'+esc(f.q)+'" oninput="khq(this.value)">'
 +'<div class="fgroup"><span class="flabel">Người bán</span><div class="pills">'+own.map(o=>'<button class="pill '+(f.by===o?'on':'')+'" data-act="khBy" data-arg="'+esc(o)+'">'+(o==='all'?'Tất cả':esc(XOWN(o)))+'</button>').join('')+'</div></div>'
 +'<div class="fgroup"><span class="flabel">Nhãn</span><div class="pills">'+tags.map(t=>'<button class="pill '+(f.tag===t?'on':'')+'" data-act="khTag" data-arg="'+esc(t)+'">'+(t==='all'?'Mọi nhãn':esc(t))+'</button>').join('')+'</div>'
 +'<span class="sp"></span><span class="muted">'+L.length+' khách</span></div></div>'
 +(L.map((c,i)=>'<div class="li click" data-act="khOpen" data-arg="'+i+'">'
   +'<div class="li-main"><div class="li-top"><b style="font-size:14px">'+esc(c.khach)+'</b>'
   +'<span class="tag '+pill(c.trang_thai)+'">'+esc(c.trang_thai)+'</span>'+(c.nhan||[]).map(t=>'<span class="tag bl">'+esc(t)+'</span>').join('')
   +'<span class="muted" style="margin-left:auto">'+esc(XOWN(c.owner))+'</span></div>'
   +'<div class="li-meta"><span>Key <b>'+num(c.so_key)+'</b> (chạy '+num(c.dang_chay)+')</span><span>Chi <b>'+XM(c.chi_tieu_k)+'</b></span>'
   +'<span>Thiết bị <b>'+num((c.thiet_bi||[]).length)+'</b></span><span>Gọi <b>'+num(c.luot_goi)+'</b></span><span>Gần nhất <b>'+ago(c.hoat_dong_cuoi)+'</b></span></div></div>'
   +ic('next','sm')+'</div>').join('')||'<div class="card muted" style="text-align:center">Không có khách phù hợp</div>');
}
async function openCustomer(i){
 const c=DB.custv[i];if(!c)return;
 let ev=[];try{const r=await api('/admin/api/keylog?limit=60&by='+encodeURIComponent(c.owner)+'&q='+encodeURIComponent(c.khach));ev=r.su_kien||[];}catch(e){}
 modal('<div class="mh"><h2>'+esc(c.khach)+'</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div>'
 +'<p class="muted">'+esc(XOWN(c.owner))+' · khách từ '+dfmt(c.lan_dau)+' · hoạt động '+ago(c.hoat_dong_cuoi)+'</p>'
 +'<div class="kgrid" style="margin-top:10px"><div class="kpi"><b>'+num(c.so_key)+'</b><small>Key</small></div>'
 +'<div class="kpi ok"><b>'+XM(c.chi_tieu_k)+'</b><small>Đã chi</small></div><div class="kpi bl"><b>'+num(c.luot_goi)+'</b><small>Lượt gọi API</small></div></div>'
 +'<div class="grp" style="padding-left:0">THIẾT BỊ ('+(c.thiet_bi||[]).length+')</div>'
 +((c.thiet_bi||[]).map(d=>'<div class="li"><div class="li-main"><div class="li-top"><b>'+esc(d.ten)+'</b> <span class="muted mono">'+esc(d.key)+'</span></div>'
   +'<div class="li-meta"><span>Kích hoạt '+dfmt(d.kich_hoat)+'</span><span>Gọi cuối '+ago(d.lan_cuoi_goi)+'</span><span>'+num(d.luot_goi)+' lượt</span></div>'
   +(d.mo_ta?'<div class="muted" style="word-break:break-all;font-size:11px;margin-top:3px">'+esc(d.mo_ta)+'</div>':'')+'</div></div>').join('')||'<p class="muted">Chưa kích hoạt thiết bị nào</p>')
 +'<div class="grp" style="padding-left:0">KEY ('+(c.keys||[]).length+')</div>'
 +((c.keys||[]).map(k=>'<div class="li"><div class="li-main"><div class="li-top"><span class="k">'+esc(k.key)+'</span>'
   +'<span class="tag '+pill(k.trang_thai)+'">'+esc(k.trang_thai)+'</span><span class="tag '+kcls(k.game)+'">'+esc(KSHORT[k.game]||k.game)+'</span></div>'
   +'<div class="li-meta"><span>'+esc(k.goi||'')+' · '+esc(k.gia||'')+'</span><span>Tạo '+dfmt(k.ngay_tao)+'</span>'
   +'<span>Hạn '+(k.ngay_het_han?dfmt(k.ngay_het_han):esc(k.thoi_han||'—'))+'</span>'
   +'<span>Hũ '+num(k.luot_goi_hu)+' · MD5 '+num(k.luot_goi_md5)+' · SW '+num(k.luot_goi_sunwin)+'</span></div></div>'
   +'<button class="btn sm" data-act="copyraw" data-arg="'+esc(k.key)+'">'+ic('copy','sm')+'</button></div>').join(''))
 +'<div class="grp" style="padding-left:0">LỊCH SỬ</div>'
 +(ev.map(e=>'<div class="evr"><div class="ei">'+evIc(e.loai)+'</div><div class="sp" style="min-width:0"><div class="b">'+esc(e.mo_ta)+'</div>'
   +'<div class="muted">'+esc(e.key||'')+(e.goi?' · '+esc(e.goi):'')+'</div></div><span class="muted nowrap">'+ago(e.at)+'</span></div>').join('')||'<p class="muted">Chưa có</p>'),true);
}

/* ─────────── 11. LỊCH SỬ KEY ─────────── */
async function vLog(){
 const f=DB.lk;
 const u='/admin/api/keylog?limit=400'+(f.by!=='all'?'&by='+encodeURIComponent(f.by):'')+(f.loai!=='all'?'&loai='+f.loai:'')+(f.q?'&q='+encodeURIComponent(f.q):'');
 const j=await api(u);
 const LO=[['all','Tất cả'],['tao_key','Tạo key'],['kich_hoat','Kích hoạt'],['goi_api','Gọi API'],['het_han','Hết hạn'],['ctv','Hành động CTV']];
 $('v').innerHTML='<div class="grid g2"><div class="card"><div class="card-h"><h2 class="sp">Tạo / kích hoạt · 14 ngày</h2></div>'
 +bars((j.theo_ngay||[]).map(x=>[x[0],x[1]]))+'<p class="muted" style="margin-top:6px">Kích hoạt: '+((j.theo_ngay||[]).reduce((s,x)=>s+num(x[2]),0))+' trong 14 ngày</p></div>'
 +'<div class="card"><div class="card-h"><h2 class="sp">Giờ tạo key</h2></div>'+(j.theo_gio?heat(j.theo_gio):'<p class="muted">—</p>')+'</div></div>'
 +'<div class="card tight"><input id="lkq" placeholder="Tìm khách, key, CTV…" value="'+esc(f.q)+'" oninput="lkq(this.value)">'
 +'<div class="fgroup"><span class="flabel">Người bán</span><div class="pills">'+['all'].concat(j.chu||[]).map(o=>'<button class="pill '+(f.by===o?'on':'')+'" data-act="lkBy" data-arg="'+esc(o)+'">'+(o==='all'?'Mọi người bán':esc(XOWN(o)))+'</button>').join('')+'</div></div>'
 +'<div class="fgroup"><span class="flabel">Loại</span><div class="pills">'+LO.map(x=>'<button class="pill '+(f.loai===x[0]?'on':'')+'" data-act="lkLoai" data-arg="'+x[0]+'">'+x[1]+'</button>').join('')+'</div></div></div>'
 +'<div class="card"><div class="card-h"><h2 class="sp">Sự kiện</h2><span class="muted">'+num(j.tong)+'</span></div>'
 +((j.su_kien||[]).map(e=>'<div class="evr"><div class="ei">'+evIc(e.loai)+'</div><div class="sp" style="min-width:0"><div class="b">'+esc(e.mo_ta)+'</div>'
   +'<div class="muted">'+(e.khach?'<b>'+esc(e.khach)+'</b> · ':'')+esc(XOWN(e.by))+(e.key?' · <span class="mono">'+esc(e.key)+'</span>':'')+(e.goi?' · '+esc(e.goi)+' '+esc(e.gia||''):'')+'</div></div>'
   +'<span class="muted nowrap">'+ago(e.at)+'</span></div>').join('')||'<p class="muted">Chưa có sự kiện</p>')+'</div>';
}

/* ─────────── 12. BÀN CƯỢC ─────────── */
function ckCard(c){
 if(!c)return '';
 if(!c.da_du_du_lieu)return '<div class="card"><div class="card-h"><span class="hi">'+ic('spark','sm')+'</span><h2>Nhịp cầu</h2></div><p class="muted">'+esc(c.ghi_chu||'')+'</p></div>';
 const b=c.backtest||{},bt=b.ty_le,cur=num(c.run_hien_tai);
 const runs=(c.cau_run&&c.cau_run!=='')?String(c.cau_run).split('-'):[];
 return '<div class="card"><div class="card-h"><span class="hi">'+ic('spark','sm')+'</span><h2 class="sp">Nhịp cầu · đọc run</h2>'
 +'<span class="tag '+(c.trang_thai==='TÁC ĐỘNG'?'act':'idle')+'">'+(c.trang_thai==='TÁC ĐỘNG'?'TÁC ĐỘNG':'CHỜ')+'</span><span class="muted">'+num(c.so_phien)+' phiên</span></div>'
 +'<div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin:8px 0">'
 +'<span class="tag '+(c.du_doan==='TAI'?'tai':c.du_doan==='XIU'?'xiu':'')+' lg">'+(c.du_doan?SIDE(c.du_doan)+' · '+Math.round(num(c.do_tin_cay)*100)+'%':'CHƯA ĐỦ CƠ SỞ')+'</span>'
 +'<span class="tag idle">nhịp '+esc(c.nhip||'?')+'</span><span class="tag idle">run '+cur+'</span>'
 +'<div style="flex:1;min-width:150px"><div class="pgb"><i style="width:'+Math.round(num(c.do_thuan)*100)+'%'+(num(c.do_thuan)>=0.7?';background:var(--ok)':'')+'"></i></div>'
 +'<small class="muted">mức '+esc(c.muc||'—')+' · luật ăn '+Math.round(num(c.do_thuan)*100)+'% / 40 phiên (RÕ ≥ 68%)</small></div></div>'
 +'<p style="font-size:13px">'+esc(c.ket_luan)+'</p>'
 +'<div class="grp" style="padding-left:0">THANG RUN GẦN NHẤT</div>'
 +(runs.length?'<div class="pills">'+runs.map((x,i)=>'<span class="pill '+(i===runs.length-1?'on':'')+'">'+esc(x)+'</span>').join('')+'</div>':'<p class="muted">—</p>')
 +((c.tin_hieu||[]).length?'<div class="grp" style="padding-left:0">TÍN HIỆU ĐANG TỒN</div><div class="pills">'
   +c.tin_hieu.map(t=>'<span class="pill '+(t.huong==='TỪ CHỐI'?'':'on')+'">'+esc(t.nguon)+' → '+(t.huong==='TỪ CHỐI'?'bị loại':SIDE(t.huong))+' ('+esc(t.trong_so)+')</span>').join('')+'</div>':'')
 +'<div class="grp" style="padding-left:0">TỰ CHẤM · '+(b.so_phien_thu||0)+' phiên gần nhất</div>'
 +'<p>Ra tín hiệu <b>'+num(b.so_lan_ra_tin_hieu)+'</b> lần · đúng <b>'+num(b.dung)+'</b>'
 +(bt!==null&&bt!==undefined?' · <b style="color:var(--'+(bt>=55?'ok':bt<50?'bad':'warn')+')">'+bt+'%</b>':'')
 +(bt!==null&&bt<50?' · <span class="tag ban">luật tự khoá: không phát tin</span>':(bt!==null&&bt>=55?' · <span class="tag act">luật đang ăn</span>':''))+'</p>'
 +'<div class="grp" style="padding-left:0">SÓNG TỶ LỆ TÀI (mỗi 10 phiên)</div><div class="pills">'
 +((c.song_ty_le_tai||[]).map(v=>'<span class="pill '+(v>=0.6?'on':'')+'">'+Math.round(v*100)+'%</span>').join(''))+'</div>'
 +'<p class="muted" style="margin-top:10px;font-size:12px">'+esc(c.luu_y||'')+'</p></div>';
}
/* v19: thẻ PHÂN TÍCH CHU KỲ NGẮN / TRUNG / DÀI */
function cnLine(cn,side){
 if(!cn)return '';const c=cn.cau;
 if(!c)return '<div class="muted" style="margin:6px 0">Cầu: <b>chưa thấy cầu rõ</b> (ngẫu nhiên / đang chuyển cầu) — đang theo ensemble.</div>';
 const col=c.phia==='TAI'?'tai':'xiu';
 return '<div style="margin:6px 0;padding:8px 10px;border:1px solid var(--line);border-radius:10px"><b>'+esc(c.ten)+'</b> <span class="tag '+(c.trang_thai==='RÕ'?'act':'')+'">'+esc(c.trang_thai)+'</span>'
  +'<div class="muted">chạy '+num(c.streak)+' phiên liền · đúng '+num(c.hit)+'/'+num(c.n)+' gần đây · độ rõ '+Math.round(num(c.do_ro)*100)+'%</div>'
  +'<div style="margin-top:4px"><span class="tag '+(c.hanh_dong==='THEO'?'act':'ban')+' lg">'+esc(c.hanh_dong)+'</span> → <b style="color:var(--'+col+')">'+SIDE(c.phia)+'</b> <span class="muted">('+(c.hanh_dong==='THEO'?'giống phiên vừa ra':'ngược phiên vừa ra')+')</span></div></div>';
}
function qcBlock(q){
 if(!q)return '';
 if(!q.da_du_du_lieu)return '<div class="muted" style="margin-top:8px">Quét loại cầu: '+esc(q.ghi_chu||'')+'</div>';
 const th=q.tong_hop||{};
 const rows=(q.mau||[]).map(r=>{
  const edge=r.co_loi_the,run=r.dang_chay;
  const tag=edge?'<span class="tag act">'+esc(r.ket_luan)+'</span>':'<span class="tag idle">'+esc(r.ket_luan)+'</span>';
  const ph=(run&&r.phia)?' → <b style="color:var(--'+(r.phia==='TAI'?'tai':'xiu')+')">'+SIDE(r.phia)+'</b>':'';
  return '<div class="evr"><div class="ei"'+(run?' style="border:1.5px solid var(--acc);color:var(--acc)"':'')+'>'+(run?'●':'○')+'</div>'
   +'<div class="sp"><div class="b">'+esc(r.ten)+' '+tag+ph+'</div>'
   +(run?'<div class="muted">đang có: '+esc(r.nhan||'')+'</div>':'<div class="muted">không xuất hiện ở phiên này</div>')
   +'<div class="muted">'+esc(r.ly_do)+'</div></div></div>';
 }).join('');
 const ch=q.cau_hien_tai||{};
 const head2='<div style="margin-top:10px;padding:8px 10px;border:1px solid var(--line);border-radius:10px"><small class="muted">CẦU HIỆN TẠI</small><div><b>'+esc(ch.ten||'—')+'</b></div><div class="muted">'+esc(ch.chi_tiet||'')+((ch.nhan_dien_them||[]).length?' · kèm: '+esc(ch.nhan_dien_them.join(', ')):'')+'</div></div>';
 return csBlock(q.trang_thai_cau)+head2+'<div class="grp" style="padding-left:0;margin-top:10px">QUÉT '+(q.mau||[]).length+' LOẠI CẦU · '+num(q.dang_chay)+' ĐANG CHẠY</div>'
  +'<p style="font-size:13px;margin:4px 0"><b>'+(th.phia?SIDE(th.phia)+' · ':'')+'</b>'+esc(th.ly_do||'')+'</p>'
  +rows+'<p class="muted" style="font-size:11.5px;margin-top:6px">'+esc(q.ghi_chu||'')+'</p>';
}
function csBlock(s){
 if(!s)return '';
 if(!s.du_lieu)return '<div class="cs-box"><small class="muted">TRẠNG THÁI CẦU</small><p class="muted" style="margin:4px 0 0">'+esc(s.ghi_chu||'')+'</p></div>';
 const cls=/ỔN/.test(s.trang_thai)?'ok':/GÃY/.test(s.trang_thai)?'bad':'warn',cl=s.con_lai;
 const kt=(s.cau_ke_tiep||[]).map(x=>esc(x.ten)+' '+Math.round(num(x.ty_le)*100)+'%').join(' · ');
 const ph=s.phia?'<b style="color:var(--'+(s.phia==='TAI'?'tai':'xiu')+')">→ '+SIDE(s.phia)+'</b>':'<b class="muted">→ CHỜ, không ép phía</b>';
 return '<div class="cs-box '+cls+'"><small class="muted">TRẠNG THÁI CẦU</small>'
  +'<div class="cs-t"><b>'+esc(s.ten||'—')+(s.tuoi?' · đã chạy '+num(s.tuoi)+' phiên':'')+'</b><span class="mpill '+cls+'"><i></i>'+esc(s.trang_thai)+'</span> '+ph+'</div>'
  +'<div class="muted">'+esc(s.ly_do||'')+'</div>'
  +(s.ho&&s.ho!=='LOAN'?'<div class="muted">'+(cl?'Lịch sử bàn: cầu này thường chạy thêm ~<b>'+cl.trung_vi+'</b> phiên (đa số '+cl.p25+'–'+cl.p75+', đo từ '+cl.n+' đợt).':'Chưa đủ đợt cầu để ước lượng còn chạy bao nhiêu phiên.')+'</div>':'')
  +(kt?'<div class="muted">Khi cầu gãy thường chuyển sang: '+kt+'</div>':'')
  +'<div class="muted" style="font-size:11px">20 phiên: TÀI '+num(s.tai_20)+'/20 · độ lệch 50 phiên z='+num(s.lech_z50)+' · '+esc(s.ghi_chu||'')+'</div></div>';
}
function czCard(cz,cn){
 const head='<div class="card"><div class="card-h"><span class="hi">'+ic('chart','sm')+'</span><h2 class="sp">Phân tích đa góc nhìn</h2>';
 if(!cz||!cz.da_du_du_lieu)return head+'<span class="tag exp">chờ dữ liệu</span></div><p class="muted">Cần ≥ 12 phiên để phân tích.</p></div>';
 const side=cz.side,pT=Math.round(num(cz.p_tai)*100),pW=side==='TAI'?pT:100-pT;
 const gn=(cz.goc_nhin||[]).map(g=>{
  const on=g.phia===side,tw=Math.round(Math.min(1,num(g.trong_so)/0.2)*100);
  return '<div class="evr"><div class="ei"'+(on?' style="border:1.5px solid var(--acc);color:var(--acc)"':'')+'>'+(g.phia==='TAI'?'T':'X')+'</div>'
  +'<div class="sp"><div class="b">'+esc(g.nhom)+' <span class="muted">· '+esc(g.ten)+'</span></div><div class="muted">'+esc(g.mo_ta||'')+'</div>'
  +'<div class="muted">ăn '+Math.round(num(g.acc)*100)+'% / '+num(g.n)+' phiên · trọng số '+(tw?tw+'%':'0 (chưa vượt may rủi)')+'</div></div>'
  +'<b class="nowrap" style="color:var(--'+(g.phia==='TAI'?'tai':'xiu')+')">'+SIDE(g.phia)+' '+Math.round((g.phia==='TAI'?num(g.p_tai):1-num(g.p_tai))*100)+'%</b></div>';
 }).join('');
 const tg=(cz.tangs||[]).map(t=>'<span class="pill'+(t.phia===side?' on':'')+'" title="'+esc(t.mo_ta||'')+'">'+esc(t.tang)+' '+num(t.window)+'p · '+esc(t.chu_ky||'—')+' → '+(t.phia?SIDE(t.phia):'—')+'</span>').join(' ');
 return head+'<span class="tag '+(side==='TAI'?'tai':'xiu')+' lg">'+SIDE(side)+' '+pW+'%</span><span class="tag act">'+num((cz.goc_nhin||[]).filter(g=>g.phia===side).length)+'/'+num((cz.goc_nhin||[]).length)+' góc nhìn đồng thuận</span></div>'
  +cnLine(cn||cz.cau_nhanh,side)+'<p class="muted" style="margin-top:2px">'+esc(cz.mo_ta||'')+'</p>'
  +(tg?'<div style="margin:6px 0">'+tg+'</div>':'')+'<div style="margin-top:6px">'+(gn||'<p class="muted">Chưa góc nhìn nào có đủ mẫu.</p>')+'</div>'+qcBlock(cz.quet_cau)+'</div>';
}
function banStreaks(li){
 /* li: mới → cũ; chỉ tính phiên có dự đoán thật (win/lose) */
 const a=li.filter(h=>h.trang_thai==='win'||h.trang_thai==='lose');
 let cur=0,curT=a.length?a[0].trang_thai:'',bw=0,bl=0,r=0,rt='';
 for(let i=0;i<a.length;i++){if(a[i].trang_thai===curT&&(i===cur))cur++;}
 for(const h of a.slice().reverse()){if(h.trang_thai===rt)r++;else{rt=h.trang_thai;r=1}if(rt==='win')bw=Math.max(bw,r);else bl=Math.max(bl,r)}
 const rate=n=>{const s=a.slice(0,n);return s.length?Math.round(s.filter(h=>h.trang_thai==='win').length*100/s.length):null};
 return {cur,curT,bw,bl,r10:rate(10),r20:rate(20),n:a.length};
}
function banBoard(li){
 const N=Math.max(50,li.length);let h='';
 for(let i=0;i<N;i++){
  const x=li[i];
  if(!x){h+='<div class="hc e"></div>';continue;}
  const st=x.trang_thai,c=st==='win'?'w':st==='lose'?'l':'s';
  const p=x.du_doan==='TAI'?'T':x.du_doan==='XIU'?'X':'–';
  h+='<div class="hc '+c+(i===0?' nw':'')+'" title="#'+esc(x.phien)+' · dự đoán '+SIDE(x.du_doan)+' · ra '+SIDE(x.ket_qua)+'"><b>'+p+'</b>'+(st==='win'?ic('check','xs'):st==='lose'?ic('close','xs'):'')+'</div>';
 }
 return '<div class="hboard">'+h+'</div>';
}
function banRow(h,newest){
 const st=h.trang_thai,cl=st==='win'?'win':st==='lose'?'lose':'skip',first=newest&&String(h.phien)===String(newest);
 const conf=(h.conf!=null&&h.conf!=='')?'<span class="cf">'+num(h.conf)+'%</span>':'';
 const pred=h.du_doan?'<span class="tag '+(h.du_doan==='TAI'?'tai':'xiu')+'">'+SIDE(h.du_doan)+'</span>'+conf:'<span class="muted">đang phân tích</span>';
 const res=h.ket_qua?'<span class="tag '+(h.ket_qua==='TAI'?'tai':'xiu')+'">'+SIDE(h.ket_qua)+'</span>':'—';
 const dice=(h.xuc_xac||[]).map(d=>'<span class="dc">'+esc(d)+'</span>').join('');
 const tong=h.tong==null?'':'<b class="tg">= '+h.tong+'</b>';
 const bd=st==='win'?ic('check','sm')+'WIN':st==='lose'?ic('close','sm')+'LOSE':'SKIP';
 return '<div class="lsr '+cl+(first?' first':'')+'"><div class="id"><span class="mono">#'+esc(h.phien)+'</span>'+(first?'<small class="nw">MỚI NHẤT</small>':'')+'</div>'
  +'<div class="pr"><small>DỰ ĐOÁN</small><div>'+pred+'</div></div><div class="ar">→</div>'
  +'<div class="rs"><small>KẾT QUẢ</small><div>'+res+dice+tong+'</div></div>'
  +'<div class="bd"><div class="lsb">'+bd+'</div></div></div>';
}
function banTable(li){
 const f=DB.bf||'all';
 const rows=li.filter(h=>f==='all'||h.trang_thai===f);
 const cnt=k=>li.filter(h=>h.trang_thai===k).length;
 const seg=[['all','Tất cả',li.length],['win','WIN',cnt('win')],['lose','LOSE',cnt('lose')]]
  .map(x=>'<button class="'+(f===x[0]?'on':'')+'" data-act="bFilt" data-arg="'+x[0]+'">'+x[1]+' <span class="muted">'+x[2]+'</span></button>').join('');
 const newest=li.length?li[0].phien:null;
 return '<div class="card hist2"><div class="card-h"><span class="hi">'+ic('chart','sm')+'</span><h2 class="sp">Lịch sử dự đoán</h2><span class="muted nowrap">'+li.length+'/50 phiên gần nhất</span></div>'
 +'<div class="hbhead"><small>Bảng 50 phiên · mới → cũ</small><div class="hleg"><span><i class="w"></i>WIN</span><span><i class="l"></i>LOSE</span></div></div>'
 +banBoard(li)
 +'<div style="display:flex;gap:10px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin-bottom:12px"><div class="seg">'+seg+'</div>'
 +'<button class="btn sm bad" data-act="resetHist" data-arg="'+esc(DB.bcode||'')+'">'+ic('trash','sm')+' Xoá lịch sử</button></div>'
 +'<div class="hlist">'+(rows.map(h=>banRow(h,newest)).join('')||'<div class="muted" style="text-align:center;padding:26px">Chưa có phiên nào — lịch sử chỉ ghi các phiên hệ thống đã dự đoán thật từ lúc chạy.</div>')+'</div></div>';
}
function banRender(j,code){
 const li=j.lich_su||[],st=j.thong_ke||{},hh=j.phien_hien_tai||{},pt=j.phien_truoc||{};
 const sl0=(document.querySelector('#v .scrollx')||{}).scrollLeft||0,sy=window.scrollY;
 const nm={hu:'BÀN HŨ',md5:'BÀN MD5',sunwin:'BÀN SUNWIN'}[code]||code;
 const note=code==='sunwin'?'Key Sunwin riêng — 1 key 1 bàn':'Key LC79 dùng chung 2 bàn Hũ + MD5';
 const S=banStreaks(li),rate=num(st.ty_le),graded=num(st.win)+num(st.lose);
 const stk=S.cur?('<b style="color:var(--'+(S.curT==='win'?'ok':'bad')+')">'+S.cur+' '+(S.curT==='win'?'thắng':'thua')+'</b>'):'<b>—</b>';
 const side=hh.du_doan;
 const predBox=side
  ?'<div class="bside '+(side==='TAI'?'tai':'xiu')+'"><div><div class="muted" style="font-size:11px;font-weight:800;letter-spacing:.06em">DỰ ĐOÁN PHIÊN #'+esc(hh.phien||'—')+'</div><div class="big" style="color:var(--'+(side==='TAI'?'tai':'xiu')+')">'+SIDE(side)+'</div></div>'
    +'<div style="margin-left:auto;text-align:right"><div class="muted" style="font-size:11px">Độ tin cậy mô hình tự tính</div><b style="font-size:20px">'+num(hh.do_tin_cay)+'%</b></div></div>'
  :'<div class="bside wait"><div><div class="muted" style="font-size:11px;font-weight:800;letter-spacing:.06em">PHIÊN #'+esc(hh.phien||'—')+'</div><div class="big" style="color:var(--tx3)">CHỜ</div></div><div class="muted" style="margin-left:auto;max-width:210px;font-size:12px">'+(hh.cau_loan?'Cầu loạn — không phát tín hiệu':'Chưa đủ cơ sở để đưa dự đoán')+'</div></div>';
 const prevBox='<div class="bside" style="background:var(--s2);border:1px solid var(--line)"><div><div class="muted" style="font-size:11px;font-weight:800;letter-spacing:.06em">PHIÊN VỪA RA #'+esc(pt.phien||'—')+'</div>'
  +'<div style="margin-top:4px">'+((pt.xuc_xac||[]).map(d=>'<span class="dc">'+esc(d)+'</span>').join(''))+' <b>= '+(pt.tong==null?'—':pt.tong)+'</b> '+(pt.ket_qua?'<span class="tag '+(pt.ket_qua==='TAI'?'tai':'xiu')+'">'+SIDE(pt.ket_qua)+'</span>':'')+'</div></div>'
  +'<div style="margin-left:auto">'+(pt.trang_thai==='win'?'<span class="tag wl-w">'+ic('check','xs')+' WIN</span>':pt.trang_thai==='lose'?'<span class="tag wl-l">'+ic('close','xs')+' LOSE</span>':'<span class="tag">—</span>')+'</div></div>';
 $('v').innerHTML='<div class="card"><div class="card-h"><span class="hi">'+ic(code==='sunwin'?'sw':code==='md5'?'hash':'dice','sm')+'</span><h2 class="sp">'+nm+'</h2><span class="muted">'+note+' · cập nhật '+dfmt(j.cap_nhat)+'</span></div>'
 +'<div class="bhero"><div style="text-align:center">'+ring(rate,rate>=55?'ok':'warn')+'<div class="muted" style="font-size:11px;margin-top:4px">thắng thực tế</div></div>'
 +'<div><div class="stats">'
 +'<div class="bmini"><small>WIN</small><b style="color:var(--ok)">'+num(st.win)+'</b></div>'
 +'<div class="bmini"><small>LOSE</small><b style="color:var(--bad)">'+num(st.lose)+'</b></div>'
 
 +'<div class="bmini"><small>Chuỗi hiện tại</small>'+stk+'</div></div>'
 +'<div class="base" style="margin-top:12px"><i style="width:'+Math.min(100,rate)+'%"></i><u></u></div>'
 +'<div class="muted" style="font-size:11.5px;margin-top:5px">Vạch giữa = 50% (mức đoán ngẫu nhiên). Mẫu '+graded+' phiên đã chấm · 10 gần nhất '+(S.r10==null?'—':S.r10+'%')+' · 20 gần nhất '+(S.r20==null?'—':S.r20+'%')+' · thắng dài nhất '+S.bw+' · thua dài nhất '+S.bl+'. Mẫu nhỏ thì dao động mạnh là bình thường.</div></div></div>'
 +'</div>'
 +'<div class="bpred">'+predBox+prevBox+'</div><div style="height:14px"></div>'
 +'<div class="grid g2">'+czCard(j.chu_ky_3_tang,j.cau_nhanh)+ckCard(j.chu_ky)+'</div>'
 +((j.phan_tich_cau&&j.phan_tich_cau.khung_da_phien&&j.phan_tich_cau.khung_da_phien.length)
   ?'<div class="card"><div class="card-h"><span class="hi">'+ic('chart','sm')+'</span><h2 class="sp">Tầng khung phiên</h2></div><div class="pills">'
    +j.phan_tich_cau.khung_da_phien.map(r=>'<span class="pill '+(r.p_tai>=0.53?'on':'')+'" title="TÀI '+r.tai+' · XỈU '+r.xiu+' · lệch '+r.lech+'">'+num(r.khung)+'p · '+(r.goc==='đảo'?'đảo':'theo')+' · '+Math.round(r.p_tai*100)+'%</span>').join('')
    +'</div>'+(j.phan_tich_cau.dong_thuan_da_khung?'<p class="muted" style="margin-top:8px">'+esc(j.phan_tich_cau.dong_thuan_da_khung.mo_ta||'')+'</p>':'')+'</div>':'')
 +'<div id="btblWrap">'+banTable(li)+'</div>';
 const w=document.querySelector('#v .scrollx');if(w)w.scrollLeft=sl0;window.scrollTo(0,sy);
}
async function vBan(code){
 if(DB.bcode!==code)DB.bf='all';DB.bcode=code;DB.bf=DB.bf||'all';
 const draw=async()=>{
  const j=await api('/admin/api/history/'+code+'?limit=50');
  DB.bj=j;banRender(j,code);
 };
 await draw();
 /* auto phân tích luôn chạy — làm mới mỗi 8s */
 every(8000,()=>{if(CUR===code)draw().catch(()=>{});});
 setAuto(true);
}

/* ─────────── 13. CTV ─────────── */
async function vCtv(){
 const j=await api('/admin/api/ctvs');DB.ctvs=j.ctvs||[];
 let pr={cho_duyet:[],lich_su:[]};try{pr=await api('/admin/api/pays');}catch(e){}
 DB.pays=pr.cho_duyet||[];DB.paysHis=pr.lich_su||[];
 drawNav();
 const url=location.origin+'/ctv';
 const act=DB.ctvs.filter(c=>c.trang_thai==='hoạt động').length;
 const debt=DB.ctvs.reduce((s,c)=>s+num(c.no_k),0);
 $('v').innerHTML='<div class="kgrid">'
 +'<div class="kpi"><div class="kl">'+ic('shield','xs')+'Tổng CTV</div><b>'+DB.ctvs.length+'</b><small>'+act+' đang hoạt động</small></div>'
 +'<div class="kpi wn"><div class="kl">'+ic('wallet','xs')+'Công nợ</div><b>'+num(debt)+'K</b><small>chưa thu</small></div>'
 +'<div class="kpi '+(DB.pays.length?'bd':'ok')+'"><div class="kl">'+ic('receipt','xs')+'Chờ duyệt</div><b>'+DB.pays.length+'</b><small>phiếu thanh toán</small></div></div>'
 +'<div class="card"><div class="card-h"><span class="hi">'+ic('link','sm')+'</span><h2 class="sp">Trang đăng nhập CTV</h2>'
 +'<button class="btn sm pri" data-act="copyraw" data-arg="'+esc(url)+'">'+ic('copy','sm')+' Copy link</button>'
 +'<button class="btn sm" data-act="openCtv">'+ic('external','sm')+' Mở trang</button></div>'
 +'<p class="mono" style="word-break:break-all;font-size:12px;margin:0">'+esc(url)+'</p></div>'
 +'<div class="btns" style="margin-bottom:12px"><button class="btn pri" data-act="ctvNew">'+ic('plus','sm')+' Thêm CTV</button>'
 +'<button class="btn" data-act="payHist">'+ic('clock','sm')+' Lịch sử thanh toán</button></div>'
 +(DB.pays.length?'<div class="card" style="border-color:var(--warn)"><div class="card-h"><span class="hi" style="background:var(--warnSoft);color:var(--warn)">'+ic('wallet','sm')+'</span><h2 class="sp">Chờ duyệt thanh toán ('+DB.pays.length+')</h2></div>'
   +'<p class="muted">Kiểm tra tiền đã về tài khoản + bill của CTV rồi mới duyệt.</p>'
   +DB.pays.map((x,i)=>'<div class="li" style="border-color:var(--warn)"><div class="li-main"><div class="li-top">'
     +'<span class="k">'+esc(x.ma)+'</span><span class="tag exp">chờ duyệt</span><b style="margin-left:auto">'+num(x.so_tien_k)+'K</b></div>'
     +'<div class="li-meta"><span>CTV <b>'+esc(x.ctv)+'</b> '+esc(x.ctv_ten||'')+'</span><span>báo lúc '+esc(String(x.bao_luc||'').slice(5,16).replace('T',' '))+'</span></div>'
     +'<div class="li-meta"><span>Nội dung CK: <b class="mono">'+esc(x.noi_dung)+'</b></span>'+(x.bill?'<span>Bill: '+esc(String(x.bill).slice(0,24))+'</span>':'')+(x.ghi_chu?'<span>'+esc(x.ghi_chu)+'</span>':'')+'</div></div>'
     +'<div class="btns"><button class="btn sm ok" data-act="payApprove" data-arg="'+i+'">'+ic('check','sm')+' Duyệt</button>'
     +'<button class="btn sm bad" data-act="payReject" data-arg="'+i+'">'+ic('close','sm')+' Từ chối</button>'
     +'<button class="btn sm" data-act="copyraw" data-arg="'+esc(x.noi_dung)+'">'+ic('copy','sm')+'</button></div></div>').join('')+'</div>':'')
 +(DB.ctvs.length?DB.ctvs.map((c,i)=>'<div class="li"><div class="li-main"><div class="li-top">'
   +'<span class="k">'+esc(c.username)+'</span><span class="tag '+(c.trang_thai==='hoạt động'?'act':'ban')+'">'+esc(c.trang_thai)+'</span>'
   +(c.thu_hoi?'<span class="tag ban">THU HỒI KEY</span>':'')+(c.cho_duyet?'<span class="tag exp">chờ duyệt TT</span>':'')
   +'<b style="margin-left:auto">'+esc(c.ten||'')+'</b></div>'
   +'<div class="li-meta"><span>Key <b>'+num(c.so_key)+'</b></span><span>Đơn <b>'+num(c.don_hang)+'</b></span><span>Đang chạy <b>'+num(c.dang_hoat_dong)+'</b></span><span>Đã kích hoạt <b>'+num(c.da_kich_hoat)+'</b></span></div>'
   +'<div class="li-meta"><span>Gói bán: <b>'+((c.goi_duoc_cap||[]).length?esc(c.goi_duoc_cap.join(', ')):'tất cả')+'</b></span>'
   +'<span>Hạn mức: <b>'+(num(c.cap_key_ngay)||'∞')+'</b>/ngày</span><span>Hoa hồng <b>'+num(c.hoa_hong)+'%</b></span><span>Doanh thu ~ <b>'+XM(c.doanh_thu_gan_key)+'</b></span></div>'
   +'<div class="li-meta"><span>Nợ <b style="color:var(--'+(num(c.no_k)?'warn':'ok')+')">'+num(c.no_k)+'K</b>'+(num(c.qua_han_k)?' <span class="tag ban">QUÁ HẠN '+num(c.qua_han_k)+'K</span>':'')+'</span>'
   +'<span>Hạn mức nợ <b>'+num(c.han_muc_k)+'K</b></span><span>Đơn chưa bill <b style="color:var(--'+(num(c.don_chua_bill)?'bad':'tx2')+')">'+num(c.don_chua_bill)+'</b></span></div></div>'
   +'<div class="btns"><button class="btn sm ok" data-act="ctvCollect" data-arg="'+i+'">'+ic('wallet','sm')+' Thu tiền</button>'
   +'<button class="btn sm" data-act="ctvLogin" data-arg="'+i+'">'+ic('key','sm')+' Gửi login</button>'
   +'<button class="btn sm pri" data-act="ctvDetail" data-arg="'+i+'">'+ic('eye','sm')+' Chi tiết</button>'
   +(c.trang_thai==='hoạt động'
     ?'<button class="btn sm bad" data-act="ctvLock" data-arg="'+i+':locked">'+ic('lock','sm')+'</button>'
     :'<button class="btn sm ok" data-act="ctvLock" data-arg="'+i+':active">'+ic('unlock','sm')+'</button>')
   +'<button class="btn sm bad" data-act="ctvDel" data-arg="'+i+'">'+ic('trash','sm')+'</button></div></div>').join('')
  :'<div class="card muted" style="text-align:center">Chưa có CTV nào</div>');
}
function ctvForm(u){
 const c=(DB.ctvs||[]).find(x=>x.username===u)||{};
 const perms=Object.assign({create_key:1,lock_key:0,extend_key:0,custom_price:0,see_calls:0},c.quyen||{});
 const PERMS=[['create_key','Tạo key'],['lock_key','Khoá / mở key'],['extend_key','Cộng hạn'],['custom_price','Tự nhập giá'],['see_calls','Xem lượt gọi']];
 const apps=c.goi_duoc_cap||[];
 modal('<div class="mh"><h2>'+(u?'Sửa CTV · '+esc(u):'Thêm CTV mới')+'</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div>'
 +(u?'':'<div class="row"><div><label>Username</label><input id="c_u" placeholder="vd: ctvminh"></div><div><label>Mật khẩu</label><input id="c_pw" placeholder="tối thiểu 4 ký tự"></div></div>')
 +'<div class="row"><div><label>Tên hiển thị</label><input id="c_name" value="'+esc(c.ten||'')+'" placeholder="vd: Minh Store"></div>'
 +(u?'<div><label>Đổi mật khẩu (trống = giữ)</label><input id="c_pw" placeholder="••••"></div>':'<div><label>Tiền tố key</label><input id="c_pre" maxlength="6" value="'+esc(c.prefix||'')+'" placeholder="VD: CTV1"></div>')+'</div>'
 +'<div class="row"><div><label>Hạn mức key/ngày (0 = ∞)</label><input id="c_max" type="number" min="0" value="'+num(c.cap_key_ngay)+'"></div>'
 +'<div><label>Hoa hồng %</label><input id="c_comm" type="number" min="0" max="100" value="'+num(c.hoa_hong)+'"></div></div>'
 +'<div class="row"><div><label>Hạn mức nợ (K)</label><input id="c_lim" type="number" min="0" value="'+num(c.han_muc_k||500)+'"></div>'
 +(u?'<div><label>Tiền tố key</label><input id="c_pre2" maxlength="6" value="'+esc(c.prefix||'')+'"></div>':'<div></div>')+'</div>'
 +'<label>Quyền</label><div class="pills">'+PERMS.map(p=>'<label class="pill" style="display:flex;gap:5px;align-items:center;text-transform:none;letter-spacing:0;margin:0;color:var(--tx2);font-size:11.5px"><input type="checkbox" class="ck" id="p_'+p[0]+'" '+(perms[p[0]]?'checked':'')+' style="width:auto;accent-color:var(--acc)"> '+p[1]+'</label>').join('')+'</div>'
 +'<label>Gói được bán (trống = tất cả)</label><div class="pills">'+DB.pkgs.map(p=>'<label class="pill" style="display:flex;gap:5px;align-items:center;text-transform:none;letter-spacing:0;margin:0;color:var(--tx2);font-size:11.5px"><input type="checkbox" class="ck pkapp" value="'+esc(p.id)+'" '+(apps.indexOf(p.id)>=0?'checked':'')+' style="width:auto;accent-color:var(--acc)"> '+esc(p.name)+' · '+esc(p.price||'?')+'</label>').join('')+'</div>'
 +'<label>Ghi chú nội bộ</label><input id="c_note" value="'+esc(c.ghi_chu||'')+'">'
 +'<button class="btn pri big" style="margin-top:13px" data-act="ctvSave" data-arg="'+esc(u||'')+'">'+ic('save','sm')+' Lưu</button>',true);
}
function ctvLoginMsg(u,pw){
 return 'TÀI KHOẢN CỘNG TÁC VIÊN\n\nTrang đăng nhập: '+location.origin+'/ctv\nTên đăng nhập: '+u+'\nMật khẩu: '+(pw||'(mật khẩu của bạn)')
 +'\n\nVào tab "Tạo key" → chọn gói → nhập TÊN KHÁCH → tạo key.'
 +'\nCuối ngày thanh toán công nợ trong tab "Thanh toán" (QR có sẵn số tiền + nội dung).'
 +'\nQuá giờ chốt mà còn nợ chưa báo thanh toán, key sẽ bị thu hồi tự động.';
}
async function ctvDetail(u){
 const j=await api('/admin/api/ctvs/'+encodeURIComponent(u));
 DB.xd={u:u,j:j,tab:'ov'};drawCtvDetail(true);
}
function drawCtvDetail(first){
 const j=DB.xd.j||{},c=j.ctv||{},cn=j.cong_no||{};
 const T=[['ov','Tổng quan'],['kh','Khách ('+((j.khach_hang||[]).length)+')'],['ls','Lịch sử key'],['ks','Key ('+((j.keys||[]).length)+')'],['no','Công nợ'],['nk','Nhật ký']];
 const tg=j.key_theo_ngay||[],loi=num(c.doanh_thu_gan_key)-num(cn.tong_nhap_k);
 let body='';
 if(DB.xd.tab==='ov'){
  body='<div class="kgrid"><div class="kpi"><b>'+num(c.so_key)+'</b><small>Tổng key</small></div>'
  +'<div class="kpi"><b>'+num(c.da_kich_hoat)+'</b><small>Đã kích hoạt ('+(num(c.so_key)?Math.round(num(c.da_kich_hoat)/num(c.so_key)*100):0)+'%)</small></div>'
  +'<div class="kpi ok"><b>'+XM(c.doanh_thu_gan_key)+'</b><small>Doanh thu bán</small></div>'
  +'<div class="kpi"><b>'+XM(cn.tong_nhap_k)+'</b><small>Tiền nhập</small></div>'
  +'<div class="kpi '+(loi>=0?'ok':'wn')+'"><b>'+XM(loi)+'</b><small>Lãi gộp ước</small></div>'
  +'<div class="kpi"><b>'+((j.khach_hang||[]).length)+'</b><small>Khách</small></div></div>'
  +'<div class="card"><div class="card-h"><h2>Key tạo theo ngày</h2></div>'+bars(tg.map(x=>[x[0],x[1]]))+'</div>'
  +'<p class="muted">Trạng thái: <b>'+esc(c.trang_thai)+'</b> · tạo '+dfmt(c.ngay_tao)+' · hạn mức nợ '+num(cn.han_muc_k)+'K · hoa hồng '+num(c.hoa_hong)+'%</p>';
 } else if(DB.xd.tab==='kh'){
  body=(j.khach_hang||[]).map(c2=>'<div class="li"><div class="li-main"><div class="li-top"><b>'+esc(c2.khach)+'</b><span class="tag '+pill(c2.trang_thai)+'">'+esc(c2.trang_thai)+'</span></div>'
   +'<div class="li-meta"><span>Key <b>'+num(c2.so_key)+'</b> (chạy '+num(c2.dang_chay)+')</span><span>Chi <b>'+XM(c2.chi_tieu_k)+'</b></span><span>Gọi <b>'+num(c2.luot_goi)+'</b></span><span>'+ago(c2.hoat_dong_cuoi)+'</span></div></div></div>').join('')||'<p class="muted">Chưa có khách</p>';
 } else if(DB.xd.tab==='ls'){
  body=(j.dong_thoi_gian||[]).map(e=>'<div class="evr"><div class="ei">'+evIc(e.loai)+'</div><div class="sp" style="min-width:0"><div class="b">'+esc(e.mo_ta)+'</div>'
   +'<div class="muted">'+(e.khach?esc(e.khach)+' · ':'')+(e.key?'<span class="mono">'+esc(e.key)+'</span>':'')+(e.goi?' · '+esc(e.goi)+' '+esc(e.gia||''):'')+'</div></div>'
   +'<span class="muted nowrap">'+ago(e.at)+'</span></div>').join('')||'<p class="muted">Chưa có</p>';
 } else if(DB.xd.tab==='ks'){
  body=(j.keys||[]).slice(0,100).map(k=>'<div class="li"><div class="li-main"><div class="li-top">'
   +'<span class="k">'+esc(k.key)+'</span><span class="tag '+pill(k.trang_thai)+'">'+esc(k.trang_thai)+'</span><span class="tag '+kcls(k.game)+'">'+esc(KSHORT[k.game]||k.game)+'</span>'
   +'<b style="margin-left:auto">'+esc(k.ten||'')+'</b></div>'
   +'<div class="li-meta"><span>'+esc(k.goi||'')+' · '+esc(k.gia||'')+'</span><span>Tạo '+dfmt(k.ngay_tao)+'</span>'
   +'<span>Hũ '+num(k.luot_goi_hu)+' · MD5 '+num(k.luot_goi_md5)+' · SW '+num(k.luot_goi_sunwin)+'</span></div></div></div>').join('')||'<p class="muted">Chưa có key</p>';
 } else if(DB.xd.tab==='no'){
  body='<div class="pills"><span class="pill '+(num(cn.no_k)?'':'on')+'">Nợ '+num(cn.no_k)+'K</span><span class="pill">Hạn mức '+num(cn.han_muc_k)+'K</span>'
  +'<span class="pill">Đã trả '+num(cn.da_tra_k)+'K / nhập '+num(cn.tong_nhap_k)+'K</span><span class="pill">Chưa bill '+num(cn.don_chua_bill)+'</span></div>'
  +((j.don_no||[]).map(o=>'<div class="evr"><div class="sp"><b>'+esc(o.id)+'</b> · '+esc(o.khach||'')+'</div><span>nợ <b>'+num(o.con_no_k)+'K</b></span><span class="muted">'+(o.bill?'có bill':'chưa bill')+'</span></div>').join(''))
  +'<div class="grp" style="padding-left:0">LỊCH SỬ THU TIỀN</div>'
  +((j.thanh_toan||[]).map(t=>'<div class="evr"><div class="ei">'+ic('wallet','sm')+'</div><div class="sp">thu <b>'+num(t.amount_k)+'K</b> '+esc(t.note||'')+'</div><span class="muted">'+esc(String(t.at).slice(5,16).replace('T',' '))+'</span></div>').join('')||'<p class="muted">Chưa thu lần nào</p>');
 } else {
  body=(j.nhat_ky||[]).map(L=>'<div class="evr"><div class="ei">'+evIc('ctv_'+L.action)+'</div><div class="sp" style="min-width:0"><div class="b">'+esc(L.action)+'</div><div class="muted">'+esc(L.detail||'')+'</div></div><span class="muted nowrap">'+esc(String(L.at||'').slice(5,16).replace('T',' '))+'</span></div>').join('')||'<p class="muted">Chưa có</p>';
 }
 const h='<div class="mh"><h2>CTV · '+esc(c.username)+' — '+esc(c.ten||'')+'</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div>'
 +'<div class="pills" style="margin:8px 0 12px">'+T.map(t=>'<button class="pill '+(DB.xd.tab===t[0]?'on':'')+'" data-act="xdTab" data-arg="'+t[0]+'">'+t[1]+'</button>').join('')+'</div>'
 +'<div id="xdb">'+body+'</div>';
 if(first)modal(h,true);else{const m=document.querySelector('#mdl .modal');if(m)m.innerHTML=h;}
}
async function ctvCollect(u,debt){
 modal('<div class="mh"><h2>Thu tiền · '+esc(u)+'</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div>'
 +'<p class="muted">Đang nợ <b>'+num(debt)+'K</b>. Nhập số tiền ĐÃ NHẬN thực tế (K). Hệ thống trừ vào đơn cũ nhất trước.</p>'
 +'<label>Số tiền đã thu (K)</label><input id="cl_amt" type="number" min="1" value="'+(num(debt)||'')+'" inputmode="numeric">'
 +'<label>Ghi chú (mã CK, giờ nhận…)</label><input id="cl_note" placeholder="tuỳ chọn">'
 +'<button class="btn ok big" style="margin-top:12px" data-act="ctvCollectGo" data-arg="'+esc(u)+'">'+ic('check','sm')+' Xác nhận đã thu</button>');
}

/* ─────────── 14. GÓI GIÁ ─────────── */
function vPkgs(){
 $('v').innerHTML='<div class="grid g2">'+DB.pkgs.map((p,i)=>pkgCard(p,i)).join('')+pkgCard({id:'',name:'',price:'',days:30,hours:0,max_devices:1,game:'all'},-1)+'</div>';
}
function pkgCard(p,i){
 const n=i<0,key=n?'new':String(i),g=p.game||'all';
 const cur=(DB.pgame||{})[key]||g;
 return '<div class="card"><div class="card-h"><span class="hi">'+ic('box','sm')+'</span><h2 class="sp">'+(n?'Thêm gói mới':esc(p.name))+'</h2>'+(n?'':'<span class="tag '+kcls(g)+'">'+esc(KSHORT[g]||g)+'</span>')+'</div>'
 +'<div class="row"><div><label>Tên gói</label><input id="pn_'+key+'" value="'+esc(p.name)+'"></div>'
 +'<div><label>Thời hạn · ngày / giờ</label><div class="row"><input id="pd_'+key+'" type="number" min="0" value="'+num(p.days)+'" placeholder="ngày"><input id="ph_'+key+'" type="number" min="0" value="'+num(p.hours)+'" placeholder="giờ"></div></div></div>'
 +'<div class="row"><div><label>Giá bán lẻ</label><input id="pp_'+key+'" value="'+esc(p.price||'')+'" placeholder="VD: 250K"></div>'
 +'<div><label>Giá nhập CTV</label><input id="pw_'+key+'" value="'+esc(p.wholesale||'')+'" placeholder="VD: 22K"></div></div>'
 +'<div class="row"><div><label>Thiết bị tối đa</label><input id="pm_'+key+'" type="number" min="1" value="'+num(p.max_devices||1)+'"></div>'
 +'<div><label>Loại key tạo ra</label><div class="pills" style="padding-top:4px">'+['lc79','sunwin','all'].map(x=>
   '<button class="pill '+(cur===x?'on':'')+'" data-act="pkgGame" data-arg="'+key+':'+x+'">'+esc(KSHORT[x]||x)+'</button>').join('')+'</div></div></div>'
 +'<div class="btns" style="margin-top:12px"><button class="btn pri" style="flex:1" data-act="pkgSave" data-arg="'+key+'">'+ic('save','sm')+' Lưu</button>'
 +(n?'':'<button class="btn bad" data-act="pkgDel" data-arg="'+key+'">'+ic('trash','sm')+'</button>')+'</div></div>';
}

/* ─────────── 15. MẪU TIN NHẮN ─────────── */
function fmtMsg(tpl,o){
 const v={key:o.key,name:o.ten||o.name||'Quý khách',price:o.gia||o.price||'—',
  package:o.goi||o.package||'Tuỳ chỉnh',duration:o.thoi_han||o.duration||'—',
  order:o.don_hang||o.order||'—',
  expiry:o.ngay_het_han?('đến '+String(o.ngay_het_han).slice(0,16).replace('T',' ')):(String(o.thoi_han||'').indexOf('Vĩnh')>=0?'Vĩnh viễn':'tính từ lúc kích hoạt ('+(o.thoi_han||'')+')'),
  tool_url:DB.set.tool_url||'(link tool — admin gửi riêng)',support:DB.set.support||'—',
  activate_url:location.origin+'/makey'};
 return String(tpl||'').replace(/\{(\w+)\}/g,(m,x)=>v[x]!=null?v[x]:m);
}
const DEMO={key:'PAXU-A7K3-M9ZD-2F9T',ten:'Anh Tú',gia:'250K',goi:'Gói 3 Ngày',thoi_han:'3 ngày',don_hang:'DH261122-AB12C'};
function vTpl(){
 const keys=Object.keys(DB.tpls);
 if(!DB.mk.tpl||!DB.tpls[DB.mk.tpl])DB.mk.tpl=keys.find(k=>DB.tpls[k]===DB.set.payment_template)||keys[0];
 const cur=DB.tpls[DB.mk.tpl]||'';
 $('v').innerHTML='<div class="split"><div>'
 +'<div class="card"><div class="card-h"><span class="hi">'+ic('msg','sm')+'</span><h2 class="sp">Chọn mẫu</h2><span class="muted">'+keys.length+' mẫu</span></div>'
 +'<div class="grid g3">'+keys.map(k=>'<button class="opt '+(DB.mk.tpl===k?'on':'')+'" data-act="tplPick" data-arg="'+esc(k)+'"><b>'+esc(DB.tnames[k]||k)+'</b>'
   +'<small style="max-height:52px;overflow:hidden">'+esc(fmtMsg(DB.tpls[k],DEMO).slice(0,70))+'…</small></button>').join('')+'</div></div>'
 +'<div class="card"><div class="card-h"><h2 class="sp">Nội dung</h2><button class="btn sm" data-act="tplReset">'+ic('refresh','sm')+' Khôi phục mẫu gốc</button></div>'
 +'<p class="muted">Bấm biến để chèn vào chỗ con trỏ.</p><div class="pills" style="margin:8px 0">'
 +['key','package','duration','price','name','order','expiry','tool_url','support'].map(x=>'<button class="pill mono" data-act="tplIns" data-arg="'+x+'">{'+x+'}</button>').join('')+'</div>'
 +'<textarea id="tpl_ta" rows="15" oninput="tplPrev()">'+esc(cur)+'</textarea>'
 +'<button class="btn pri big" style="margin-top:12px" data-act="tplSave">'+ic('save','sm')+' Lưu nội dung &amp; dùng mẫu này</button></div></div>'
 +'<div class="card aside-sticky"><div class="card-h"><h2>Xem trước</h2></div><p class="muted">Khách demo · Gói 3 ngày · 250K</p>'
 +'<div class="msg" id="tpl_prev"></div><button class="btn big" style="margin-top:10px" data-act="tplCopy">'+ic('copy','sm')+' Copy bản xem trước</button></div></div>';
 tplPrev();
}
function tplPrev(){const t=$('tpl_ta');if(!t)return;const e=$('tpl_prev');if(e)e.textContent=fmtMsg(t.value,DEMO);}

/* ─────────── 16. CÀI ĐẶT ─────────── */

async function vSec(){
 $('v').innerHTML='<div class="card"><p class="muted">Đang tải…</p></div>';
 const j=await api('/admin/api/security');
 const ck=(j.checks||[]).map(c=>'<tr><td><b>'+esc(c.ten)+'</b></td><td><span class="tag '+(c.ok?'act':'exp')+'">'+(c.ok?'✓ ĐẠT':'! CHƯA')+'</span></td><td class="muted">'+esc(c.ghi_chu)+'</td></tr>').join('');
 const lk=(j.ip_dang_khoa||[]).map(x=>'<div style="display:flex;gap:8px;align-items:center;margin-top:6px"><span class="mono sp">'+esc(x.ip)+'</span><span class="muted">còn ~'+num(x.con_lai_phut)+'′</span><button class="btn sm" data-act="unblock" data-arg="'+esc(x.ip)+'">Mở khoá</button></div>').join('')||'<p class="muted">Không có IP nào đang bị khoá.</p>';
 const EV={dang_nhap:'Đăng nhập',dang_nhap_sai:'Đăng nhập SAI',dang_xuat:'Đăng xuất',khoa_ip:'Khoá IP',thu_hoi_phien:'Thu hồi phiên',mo_khoa_ip:'Mở khoá IP',csrf_origin:'Chặn Origin lạ',csrf_token:'Chặn CSRF'};
 const lg=(j.nhat_ky||[]).map(x=>'<tr><td class="mono nowrap">'+esc(String(x.t||'').replace('T',' ').slice(0,19))+'</td><td><b style="color:var(--'+(/sai|khoa|csrf/.test(x.ev)?'bad':'tx')+')">'+esc(EV[x.ev]||x.ev)+'</b></td><td class="mono">'+esc(x.ip)+'</td><td class="muted">'+esc(x.note||'')+'</td></tr>').join('')||'<tr><td colspan="4" class="muted">Chưa có sự kiện.</td></tr>';
 $('v').innerHTML='<div class="split"><div>'
 +'<div class="card"><div class="card-h"><span class="hi">'+ic('lock','sm')+'</span><h2 class="sp">Kiểm tra cấu hình</h2></div><div class="scrollx"><table><tbody>'+ck+'</tbody></table></div>'
 +'<p class="muted" style="margin-top:10px">IP của bạn: <span class="mono">'+esc(j.ip_hien_tai)+'</span> · Phiên: '+num(j.idle_phut)+' phút không thao tác / tối đa '+num(j.toi_da_gio)+' giờ</p></div>'
 +'<div class="card"><div class="card-h"><span class="hi">'+ic('shield','sm')+'</span><h2 class="sp">IP đang bị khoá</h2></div>'+lk+'</div>'
 +'<div class="card"><div class="card-h"><span class="hi">'+ic('logout','sm')+'</span><h2 class="sp">Thu hồi mọi phiên</h2></div><p class="muted">Đăng xuất tất cả thiết bị đang mở admin (kể cả máy này). Dùng khi nghi lộ mật khẩu.</p><button class="btn bad big" data-act="revoke">Đăng xuất mọi thiết bị</button></div></div>'
 +'<div><div class="card"><div class="card-h"><span class="hi">'+ic('clock','sm')+'</span><h2 class="sp">Nhật ký kiểm toán</h2></div><div class="scrollx"><table><thead><tr><th>Thời gian</th><th>Sự kiện</th><th>IP</th><th>Ghi chú</th></tr></thead><tbody>'+lg+'</tbody></table></div></div></div></div>';
}
async function vSet(){
 if(!DB.ov){try{DB.ov=await api('/admin/api/overview');}catch(e){}}
 const a=(DB.ov&&DB.ov.key_admin_console)||{};
 const api1=location.origin+'/api/'+(a.token||'<token>')+'/hu';
 $('v').innerHTML='<div class="split"><div>'
 +'<div class="card"><div class="card-h"><span class="hi">'+ic('gear','sm')+'</span><h2 class="sp">Thông tin gửi khách</h2></div>'
 +'<label>Link tool (gửi kèm tin nhắn)</label><input id="s_tool" value="'+esc(DB.set.tool_url||'')+'" placeholder="https://… link tool">'
 +'<label>Liên hệ hỗ trợ</label><input id="s_sup" value="'+esc(DB.set.support||'')+'" placeholder="VD: @paw_support">'
 +'<label>Tiền tố key mặc định</label><input id="s_pre" maxlength="6" value="'+esc(DB.set.default_prefix||'PAXU')+'">'
 +'<button class="btn pri big" style="margin-top:13px" data-act="setSave">'+ic('save','sm')+' Lưu cài đặt</button></div>'
 +'<div class="card"><div class="card-h"><span class="hi">'+ic('save','sm')+'</span><h2 class="sp">Sao lưu &amp; dữ liệu</h2><span class="tag '+((DB.ov&&DB.ov.gist_backup)?'act':'exp')+'">'+((DB.ov&&DB.ov.gist_backup)?'Gist đang bật':'Gist chưa bật')+'</span></div>'
 +'<p class="muted">Key lưu trong store của server. Nếu chạy Render free (không ổ đĩa), nên bật Gist để redeploy không mất key.</p>'
 +'<div class="btns"><button class="btn sm" data-act="dlBak">'+ic('download','sm')+' Backup JSON (đầy đủ)</button>'
 +'<button class="btn sm" data-act="napBak">'+ic('upload','sm')+' Nạp backup</button>'
 +'<input type="file" id="fBak" accept=".json,application/json" style="display:none">'
 +'<a class="btn sm" href="/admin/api/export.csv">'+ic('download','sm')+' Xuất CSV</a>'
 +'<button class="btn sm" data-act="reload">'+ic('refresh','sm')+' Tải lại dữ liệu</button>'
 +'<button class="btn sm" data-act="theme">'+ic('moon','sm')+' Đổi giao diện</button></div></div></div>'
 +'<div><div class="card"><div class="card-h"><span class="hi">'+ic('key','sm')+'</span><h2 class="sp">Token API quản trị</h2></div>'
 +'<p class="muted">Dùng cho endpoint /api/&lt;token&gt;/… (tool khách gọi). Không chia sẻ công khai.</p>'
 +'<p class="mono" style="word-break:break-all;font-size:12px">'+esc(a.token||'—')+'</p>'
 +'<div class="btns"><button class="btn sm" data-act="copyraw" data-arg="'+esc(a.token||'')+'">'+ic('copy','sm')+' Copy token</button>'
 +'<button class="btn sm" data-act="copyraw" data-arg="'+esc(api1)+'">'+ic('copy','sm')+' Copy URL mẫu</button></div>'
 +'<label style="margin-top:14px">Key admin (dùng để mở tool)</label><p class="mono" style="word-break:break-all;font-size:12px">'+esc(a.key||'—')+'</p>'
 +'<button class="btn sm" data-act="copyraw" data-arg="'+esc(a.key||'')+'">'+ic('copy','sm')+' Copy key admin</button></div>'
 +'<div class="card"><div class="card-h"><span class="hi">'+ic('lock','sm')+'</span><h2 class="sp">Phiên đăng nhập</h2></div>'
 +'<p class="muted">Phiên hết hạn sau 30 phút không thao tác (tối đa 10 giờ). Xem nhật ký & thu hồi phiên ở trang Bảo mật.</p>'
 +'<button class="btn bad big" data-act="logout">'+ic('logout','sm')+' Đăng xuất</button></div></div></div>';
}

/* ─────────── 17. HƯỚNG DẪN ─────────── */
function vGuide(){
 const B=location.origin;
 const ep='POST '+B+'/makey   {"key":"PAXU-XXXX-XXXX-XXXX"}\n'
 +'GET  '+B+'/api/<TOKEN>/hu       (LC79 · bàn Hũ)\n'
 +'GET  '+B+'/api/<TOKEN>/md5      (LC79 · bàn MD5) — cùng token với /hu\n'
 +'GET  '+B+'/api/<TOKEN>/sunwin   (Sunwin)\n'
 +'GET  '+B+'/api/<TOKEN>/history/<code>\n'
 +'Header bắt buộc: X-Device-ID';
 $('v').innerHTML='<div class="grid g2" style="align-items:start">'
 +'<div class="card"><div class="card-h"><span class="hi">'+ic('book','sm')+'</span><h2>Luồng bán key</h2></div>'
 +'<p class="muted" style="line-height:1.9">1 · Vào <b>Bán key</b> → chọn <b>KEY LC79</b> hoặc <b>KEY SUNWIN</b> → tạo key + copy tin nhắn gửi khách.<br>'
 +'2 · Khách mở tool, dán key vào ô KÍCH HOẠT.<br>'
 +'3 · Tool tự gọi API dự đoán mỗi 4 giây kèm mã thiết bị.</p></div>'
 +'<div class="card"><div class="card-h"><span class="hi">'+ic('key','sm')+'</span><h2>Phân quyền key</h2></div>'
 +'<div class="pills" style="margin:8px 0"><span class="tag idle">KEY LC79</span> mở <b>/hu</b> + <b>/md5</b></div>'
 +'<div class="pills" style="margin:8px 0"><span class="tag sw">KEY SUNWIN</span> chỉ mở <b>/sunwin</b></div>'
 +'<p class="muted">LC79 gọi /sunwin (hoặc ngược lại) → 403 wrong_game. Key loại "all" cũ vẫn mở mọi bàn.</p></div>'
 +'<div class="card" style="grid-column:1/-1"><div class="card-h"><span class="hi">'+ic('bolt','sm')+'</span><h2 class="sp">Endpoint</h2></div>'
 +'<div class="msg mono" style="font-size:11.5px">'+esc(ep)+'</div>'
 +'<div class="btns" style="margin-top:10px"><button class="btn sm" data-act="copyraw" data-arg="'+esc(B)+'">'+ic('copy','sm')+' Copy URL gốc</button>'
 +'<button class="btn sm" data-act="copyraw" data-arg="'+esc(ep)+'">'+ic('copy','sm')+' Copy endpoint</button></div></div></div>';
}

/* ─────────── 18. HÀNH ĐỘNG (dispatch) ─────────── */
function copyText(t,label){
 const done=()=>toast('Đã copy '+(label||''));
 if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(done).catch(()=>fallback(t,done));}
 else fallback(t,done);
}
function fallback(t,done){
 const a=document.createElement('textarea');a.value=t;a.style.cssText='position:fixed;top:0;left:0;opacity:0';
 document.body.appendChild(a);a.select();
 try{document.execCommand('copy');done();}catch(e){toast('Không copy được — copy tay giúp');}
 a.remove();
}
async function withBtn(el,fn){
 if(el){el.disabled=true;el.classList.add('load');}
 try{await fn();}catch(e){toast(String(e&&e.message||'Lỗi'));}
 finally{if(el){el.disabled=false;el.classList.remove('load');}}
}
/* v29: BACKUP / NẠP DATA — tải toàn bộ key+gói+đơn+CTV+cài đặt, nạp lại không sợ mất */
function dlBak(){location.href='/admin/api/backup'}
async function napBackup(inp){
 const f=inp&&inp.files&&inp.files[0];inp.value='';if(!f)return;
 if(!confirm('Nạp backup sẽ GHI ĐÈ key/gói/đơn/CTV trùng và THÊM cái mới (không xoá dữ liệu hiện có). Tiếp tục?'))return;
 let j;try{j=JSON.parse(await f.text());}catch(e){toast('File không đọc được — phải là file backup JSON');return;}
 try{const r=await post('/admin/api/backup/nap',j);
  if(r&&r.ok){toast(r.thong_bao||'Đã nạp backup');DB.keysAt=0;await reload();}
  else toast((r&&r.thong_bao)||'Nạp thất bại');
 }catch(e){toast('Nạp thất bại')}
}

const ACT={
 close:()=>closeModal(),
 eye:()=>{const p=$('pw');if(p)p.type=p.type==='password'?'text':'password';},
 login:()=>doLogin(),
 resetHist:async(code)=>{if(!confirm('XOÁ TOÀN BỘ lịch sử chấm điểm của bàn này? Không thể hoàn tác.'))return;
  try{await post('/admin/api/history/'+code+'/reset');toast('Đã xoá lịch sử bàn');await reload();}catch(e){}},
 logout:async()=>{try{await post('/admin/logout');}catch(e){}CSRF='';location.reload();},
 dlBak:()=>dlBak(),
 napBak:()=>{const f=$('fBak');if(f)f.click();},
 theme:()=>toggleTheme(),
  qs:()=>qsOpen(),
  qsGame:(g)=>{qsRead();QS.game=g;const l=qsList();QS.pkg=(l.find(p=>p.id===DB.mk.pkg)||l[0]||{}).id||'';qsDraw();},
  qsPkg:(id)=>{qsRead();QS.pkg=id;qsDraw();},
  qsGo:(x,el)=>withBtn(el,qsCreate),
  qsAgain:()=>{QS.res=null;QS.name='';QS.n=1;QS.price='';qsDraw();},
  qsCopy:(i)=>{const r=QS.res;if(r&&r.msgs[+i])copyText(r.msgs[+i],'tin nhắn');},
  qsCopyKey:(i)=>{const r=QS.res;if(r&&r.keys[+i])copyText(r.keys[+i],'key');},
  qsCopyAll:()=>{if(QS.res)copyText(QS.res.msgs.join('\n\n'),'tất cả tin');},
  palKey:(i)=>{const k=PAL.keys[+i];closeModal();if(k)openKeyEdit(k);},
 reload:()=>reload(),
 unblock:async(ip)=>{await post('/admin/api/security/unblock',{ip});toast('Đã mở khoá');vSec();},
 revoke:async()=>{if(!confirm('Đăng xuất mọi thiết bị?'))return;await post('/admin/api/security/revoke');CSRF='';location.reload();},
 palette:()=>palette(),
 go:(k)=>{if(!k)return;if($('mdl'))closeModal();go(k);},
 'go-close':(k)=>{closeModal();go(k);},
 more:()=>{
  const rest=Object.keys(VIEWS).filter(k=>TABS.indexOf(k)<0);
  modal('<div class="mh"><h2>Đi tới trang</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div><div class="opts">'
   +rest.map(k=>'<button class="opt" data-act="go-close" data-arg="'+k+'"><b>'+ic(VIEWS[k].i,'sm')+' '+esc(VIEWS[k].t)+'</b><small>'+esc(VIEWS[k].g)+'</small></button>').join('')+'</div>');
 },
 alertgo:(g)=>{if(g)go(g);},
 copyraw:(t)=>{if(t)copyText(t);},
 renew:(i)=>{const r=(DB.ins&&DB.ins.gia_han||[])[+i];if(r)copyText(renewMsg(r),'lời nhắn gia hạn');},
 /* bán key */
 mkGame:(g)=>{DB.mk.game=g;DB.mk.pkg='';vCreate();},
 mkPkg:(id)=>{const d=$('o_days'),h=$('o_hours');if(d)DB.mk.days=d.value;if(h)DB.mk.hours=h.value;DB.mk.pkg=id;vCreate();},
 mkQuick:(v)=>{const a=String(v||'').split(':');const d=$('o_days'),h=$('o_hours');if(d)d.value=a[0];if(h)h.value=a[1];
   DB.mk.days=a[0];DB.mk.hours=a[1];toast('Đã điền '+(+a[0]?(a[0]+' ngày '):'')+(+a[1]?(a[1]+' giờ'):''));},
 mkTpl:(k)=>{DB.mk.tpl=k;
   const r=DB.mk.res;if(r)r.msgs=r.keys.map(key=>fmtMsg(DB.tpls[k],{key:key,ten:r.name,gia:r.price,goi:r.goi,thoi_han:r.thoi_han,don_hang:r.order}));
   const el=$('mkres');if(el)el.innerHTML=mkResult();},
 copyMsg:(i)=>{const r=DB.mk.res;if(r&&r.msgs[+i])copyText(r.msgs[+i],'tin nhắn');},
 copyMsgKey:(i)=>{const r=DB.mk.res;if(r&&r.keys[+i])copyText(r.keys[+i],'key');},
 copyAll:()=>{if(DB.mk.res)copyText(DB.mk.msgs.join('\n\n'),'tất cả tin');},
 mkGo:(x,el)=>withBtn(el,async()=>{
  const mk=DB.mk;
  const body={count:+($('o_n').value||1),name:($('o_name').value||'').trim(),price:($('o_price').value||'').trim(),
   prefix:($('o_pre').value||'').trim(),note:($('o_note').value||'').trim(),game:mk.game};
  if(mk.pkg==='_c'){body.days=$('o_days').value;body.hours=$('o_hours').value;if(!num(body.days)&&!num(body.hours))return toast('Nhập số ngày hoặc giờ');}
  else if(mk.pkg==='_p')body.permanent=1;
  else if(mk.pkg)body.package_id=mk.pkg;
  else return toast('Chọn gói thời hạn');
  const j=await post('/admin/api/keys',body);
  if(!j||!j.ok)return toast((j&&j.thong_bao)||'Không tạo được key');
  const pk=DB.pkgs.find(p=>p.id===mk.pkg);
  mk.res={order:j.don_hang,goi:j.goi,thoi_han:j.thoi_han,name:body.name,price:body.price||(pk&&pk.price)||'',
   keys:(j.tin_nhan_thanh_toan||[]).map(x=>x.key),game:mk.game,
   msgs:(j.tin_nhan_thanh_toan||[]).map(x=>fmtMsg(DB.tpls[mk.tpl],{key:x.key,ten:body.name,gia:body.price||(pk&&pk.price)||'',goi:j.goi,thoi_han:j.thoi_han,don_hang:j.don_hang}))};
  DB.keysAt=0;
  toast('Đã tạo '+j.da_tao+' key');
  const el2=$('mkres');if(el2){el2.innerHTML=mkResult();el2.scrollIntoView({behavior:'smooth',block:'start'});}
 }),
 qPrice:(id,el)=>withBtn(el,async()=>{
  const v=($('qp_'+id)||{}).value||'',sync=($('qs_'+id)&&$('qs_'+id).checked)?1:0;
  const j=await post('/admin/api/packages/'+encodeURIComponent(id)+'/price',{price:v,sync_keys:sync});
  toast((j&&j.thong_bao)||'Đã lưu');await loadBase();vCreate();
 }),
 /* key list */
 bFilt:(v)=>{DB.bf=v;const w=$('btblWrap');if(w&&DB.bj)w.innerHTML=banTable(DB.bj.lich_su||[]);},
 kSt:(v)=>{DB.kf.st=v;DB.page=40;vKeys();},
 kBy:(v)=>{DB.kf.by=v;DB.page=40;vKeys();},
 kGame:(v)=>{DB.kf.game=v;DB.page=40;vKeys();},
 kSort:(v)=>{DB.kf.sort=v;DB.page=40;vKeys();},
 sel:(i,el)=>{const k=DB.kv[+i];if(!k)return;if(el.checked)DB.sel.add(k.id);else DB.sel.delete(k.id);renderKeyList(DB.kv.slice(0,DB.page),DB.kv);},
 selAll:()=>{DB.kv.forEach(k=>DB.sel.add(k.id));renderKeyList(DB.kv.slice(0,DB.page),DB.kv);},
 bulkClear:()=>{DB.sel.clear();renderKeyList(DB.kv.slice(0,DB.page),DB.kv);},
 bulkCopy:()=>copyText(Array.from(DB.sel).join('\n'),'key'),
 bulk:(a,el)=>withBtn(el,async()=>{
  if(a==='delete'&&!confirm('Xoá hẳn '+DB.sel.size+' key đã chọn?'))return;
  const j=await post('/admin/api/keys-bulk',{ids:Array.from(DB.sel),action:a});
  toast((j&&j.thong_bao)||'Xong');DB.sel.clear();DB.keys=[];DB.keysAt=0;await vKeys(true);
 }),
 kAct:(v,el)=>{const a=String(v||'').split(':');return withBtn(el,async()=>{
  const k=DB.kv[+a[0]];if(!k)return;
  const j=await post('/admin/api/keys/'+encodeURIComponent(k.id),{status:a[1]});
  toast((j&&j.thong_bao)||'Đã cập nhật');DB.keys=[];DB.keysAt=0;await vKeys(true);
 });},
 kEdit:(i)=>{const k=DB.kv[+i];if(!k)return;openKeyEdit(k);},
 kMsg:(i)=>{const k=DB.kv[+i];if(!k)return;openKeyMsg(k);},
 /* đơn hàng */
 ordAct:(v,el)=>{const a=String(v||'').split(':');return withBtn(el,async()=>{
  const o=DB.orders[+a[0]];if(!o)return;
  if(a[1]==='delete'&&!confirm('Xoá đơn '+o.id+' + toàn bộ key của đơn?'))return;
  const body=a[1]==='status'?{status:'đã giao'}:a[1]==='bill'?{bill_ok:1}:{delete:1};
  const j=await post('/admin/api/orders/'+encodeURIComponent(o.id),body);
  toast((j&&j.thong_bao)||'Đã cập nhật');await vOrders();
 });},
 ordCopy:(i)=>{const o=DB.orders[+i];if(o)copyText((o.keys||[]).join('\n'),'key của đơn');},
 /* khách */
 khBy:(v)=>{DB.kfq.by=v;vCustomers();},
 khTag:(v)=>{DB.kfq.tag=v;vCustomers();},
 khOpen:(i)=>openCustomer(+i),
 /* log */
 lkBy:(v)=>{DB.lk.by=v;vLog();},
 lkLoai:(v)=>{DB.lk.loai=v;vLog();},
 /* ctv */
 openCtv:()=>window.open(location.origin+'/ctv','_blank'),
 ctvNew:()=>ctvForm(''),
 ctvDetail:(i)=>{const c=DB.ctvs[+i];if(c)ctvDetail(c.username);},
 xdTab:(t)=>{DB.xd.tab=t;drawCtvDetail(false);},
 ctvCollect:(i)=>{const c=DB.ctvs[+i];if(c)ctvCollect(c.username,c.no_k);},
 ctvCollectGo:(u,el)=>withBtn(el,async()=>{
  const j=await post('/admin/api/ctvs/'+encodeURIComponent(u)+'/collect',{amount_k:($('cl_amt')||{}).value,note:($('cl_note')||{}).value});
  toast((j&&j.thong_bao)||'Đã ghi thu');closeModal();await vCtv();
 }),
 ctvLock:(v,el)=>{const a=String(v||'').split(':');return withBtn(el,async()=>{
  const c=DB.ctvs[+a[0]];if(!c)return;
  const j=await post('/admin/api/ctvs/'+encodeURIComponent(c.username),{status:a[1]});
  toast((j&&j.thong_bao)||'Đã cập nhật');await vCtv();
 });},
 ctvDel:(i)=>withBtn(null,async()=>{
  const c=DB.ctvs[+i];if(!c||!confirm('Xoá CTV '+c.username+'? Key cũ vẫn giữ nguyên.'))return;
  const j=await post('/admin/api/ctvs/'+encodeURIComponent(c.username),{delete:1});
  toast((j&&j.thong_bao)||'Đã xoá');await vCtv();
 }),
 ctvLogin:(i)=>{
  const c=DB.ctvs[+i];if(!c)return;
  modal('<div class="mh"><h2>Gửi login · '+esc(c.username)+'</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div>'
  +'<p class="muted">Mật khẩu cũ đã mã hoá nên không xem lại được. Đặt mật khẩu mới rồi copy tin gửi CTV.</p>'
  +'<label>Mật khẩu mới</label><input id="xpw" placeholder="tối thiểu 4 ký tự">'
  +'<div class="msg" id="xlm" style="margin-top:12px">'+esc(ctvLoginMsg(c.username,'(mật khẩu)'))+'</div>'
  +'<div class="btns" style="margin-top:11px"><button class="btn pri" style="flex:1" data-act="ctvLoginGo" data-arg="'+esc(c.username)+'">Đặt mật khẩu + Copy</button>'
  +'<button class="btn" data-act="ctvLoginCopy" data-arg="'+esc(c.username)+'">Chỉ copy</button></div>');
 },
 ctvLoginGo:(u,el)=>withBtn(el,async()=>{
  const pw=($('xpw').value||'').trim();
  if(pw.length<4)return toast('Mật khẩu tối thiểu 4 ký tự');
  const j=await post('/admin/api/ctvs/'+encodeURIComponent(u),{password:pw});
  if(!j||!j.ok)return toast((j&&j.thong_bao)||'Lỗi');
  copyText(ctvLoginMsg(u,pw),'tin nhắn login');closeModal();
 }),
 ctvLoginCopy:(u)=>copyText(ctvLoginMsg(u,'(mật khẩu)'),'tin nhắn login'),
 ctvSave:(u,el)=>withBtn(el,async()=>{
  const perms={};
  [['create_key'],['lock_key'],['extend_key'],['custom_price'],['see_calls']].forEach(p=>{const e=$('p_'+p[0]);if(e)perms[p[0]]=e.checked?1:0;});
  const apps=$$('.pkapp').filter(x=>x.checked).map(x=>x.value);
  const pre=(($('c_pre')||{}).value!==undefined)?($('c_pre')||{}).value:(($('c_pre2')||{}).value||'');
  const body={name:($('c_name')||{}).value||'',max_keys_per_day:($('c_max')||{}).value,credit_limit_k:($('c_lim')||{}).value,
   commission_pct:($('c_comm')||{}).value,perms:perms,allowed_packages:apps,
   key_prefix:(pre||'').trim(),note:(($('c_note')||{}).value||'').trim()};
  const pw=(($('c_pw')||{}).value||'').trim();
  let url;
  if(!u){body.username=(($('c_u')||{}).value||'').trim();if(!pw)return toast('Nhập mật khẩu cho CTV mới');body.password=pw;url='/admin/api/ctvs';}
  else{if(pw)body.password=pw;url='/admin/api/ctvs/'+encodeURIComponent(u);}
  const j=await post(url,body);
  if(j&&j.ok){toast(j.thong_bao||'Đã lưu');closeModal();await vCtv();}else toast((j&&j.thong_bao)||'Lỗi');
 }),
 /* thanh toán */
 payApprove:(i)=>{
  const x=DB.pays[+i];if(!x)return;
  modal('<div class="mh"><h2>Duyệt thanh toán · '+esc(x.ctv)+'</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div>'
  +'<p class="muted">Phiếu yêu cầu <b>'+num(x.so_tien_k)+'K</b>. Chỉ duyệt khi tiền ĐÃ VỀ tài khoản + có bill. Nhập số tiền THỰC NHẬN (K).</p>'
  +'<label>Số tiền thực nhận (K)</label><input id="tt_amt" type="number" min="1" value="'+num(x.so_tien_k)+'">'
  +'<label>Ghi chú</label><input id="tt_note" placeholder="tuỳ chọn (VD: đã nhận 21:45)">'
  +'<button class="btn ok big" style="margin-top:12px" data-act="payGo" data-arg="'+i+':approve">'+ic('check','sm')+' Xác nhận đã nhận tiền</button>');
 },
 payReject:(i)=>{
  const x=DB.pays[+i];if(!x)return;
  modal('<div class="mh"><h2>Từ chối phiếu · '+esc(x.ctv)+'</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div>'
  +'<p class="muted">Từ chối khi CTV đang quá hạn → hệ thống sẽ thu hồi toàn bộ key của CTV.</p>'
  +'<label>Lý do</label><input id="tt_note" placeholder="VD: chưa thấy tiền về">'
  +'<button class="btn bad big" style="margin-top:12px" data-act="payGo" data-arg="'+i+':reject">Từ chối</button>');
 },
 payGo:(v,el)=>{const a=String(v||'').split(':');return withBtn(el,async()=>{
  const x=DB.pays[+a[0]];if(!x)return;
  const j=await post('/admin/api/pays/'+encodeURIComponent(x.id),{action:a[1],amount_k:($('tt_amt')||{}).value,note:($('tt_note')||{}).value});
  toast((j&&j.thong_bao)||'Đã xử lý');closeModal();await vCtv();
 });},
 payHist:async()=>{
  let L=DB.paysHis;
  if(!L.length){try{const j=await api('/admin/api/pays');L=j.lich_su||[];}catch(e){L=[];}}
  modal('<div class="mh"><h2>Lịch sử thanh toán CTV</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div>'
  +'<div style="max-height:64vh;overflow:auto">'+(L.map(x=>'<div class="li"><div class="li-main"><div class="li-top">'
   +'<span class="k">'+esc(x.ma)+'</span><span class="tag '+(x.trang_thai==='da_duyet'?'act':'ban')+'">'+(x.trang_thai==='da_duyet'?'đã duyệt':'từ chối')+'</span>'
   +'<b style="margin-left:auto">'+num(x.trang_thai==='da_duyet'?x.thuc_nhan_k:x.so_tien_k)+'K</b></div>'
   +'<div class="li-meta"><span>CTV <b>'+esc(x.ctv)+'</b></span><span>'+esc(String(x.duyet_luc||x.tao_luc||'').slice(0,16).replace('T',' '))+'</span>'
   +(x.ghi_chu_admin?'<span>'+esc(x.ghi_chu_admin)+'</span>':'')+'</div></div></div>').join('')||'<p class="muted">Chưa có</p>')+'</div>',true);
 },
 /* gói */
 pkgGame:(v)=>{const a=String(v||'').split(':');DB.pgame[a[0]]=a[1];vPkgs();},
 pkgSave:(k,el)=>withBtn(el,async()=>{
  const g=x=>{const e=$('p'+x+'_'+k);return e?e.value:'';};
  const isNew=k==='new';
  const pid=isNew?'':(DB.pkgs[+k]||{}).id;
  const body={id:pid,name:g('n'),price:g('p'),wholesale:g('w'),days:g('d'),hours:g('h'),max_devices:g('m'),game:(DB.pgame||{})[k]||'all'};
  const j=await post('/admin/api/packages',body);
  if(j&&j.ok){toast('Đã lưu gói');await loadBase();vPkgs();}else toast((j&&j.thong_bao)||'Lỗi');
 }),
 pkgDel:(k,el)=>withBtn(el,async()=>{
  const p=DB.pkgs[+k];if(!p||!confirm('Xoá gói '+p.name+'?'))return;
  await post('/admin/api/packages',{id:p.id,delete:1});await loadBase();vPkgs();
 }),
 /* mẫu tin */
 tplPick:(k)=>{const ta=$('tpl_ta');if(ta&&DB.mk.tpl)DB.tpls[DB.mk.tpl]=ta.value;DB.mk.tpl=k;vTpl();},
 tplIns:(v)=>{const ta=$('tpl_ta');if(!ta)return;const a=ta.selectionStart,b=ta.selectionEnd,s='{'+v+'}';
  ta.value=ta.value.slice(0,a)+s+ta.value.slice(b);ta.focus();ta.selectionStart=ta.selectionEnd=a+s.length;tplPrev();},
 tplPrev:()=>tplPrev(),
 tplCopy:()=>copyText(fmtMsg(($('tpl_ta')||{}).value||'',DEMO),'bản xem trước'),
 tplReset:()=>{const ta=$('tpl_ta');if(ta)ta.value=DB.tpls[DB.mk.tpl]||'';tplPrev();},
 tplSave:(x,el)=>withBtn(el,async()=>{
  const t=($('tpl_ta')||{}).value||'';
  if(!t.trim())return toast('Nội dung trống');
  const j=await post('/admin/api/settings',{payment_template:t});
  if(j&&j.ok){await loadBase();toast('Đã lưu mẫu tin nhắn');}else toast((j&&j.thong_bao)||'Lỗi');
 }),
 /* cài đặt */
 setSave:(x,el)=>withBtn(el,async()=>{
  const j=await post('/admin/api/settings',{tool_url:($('s_tool')||{}).value||'',support:($('s_sup')||{}).value||'',default_prefix:($('s_pre')||{}).value||''});
  if(j&&j.ok){DB.set=j.settings;toast('Đã lưu cài đặt');}else toast((j&&j.thong_bao)||'Lỗi');
 })
};

/* ─────────── 19. MODAL NỘI DUNG ─────────── */
function findKey(id){return (DB.keys||[]).find(x=>x.id===id)||(DB.kv||[]).find(x=>x.id===id);}
function openKeyMsg(k){
 const sel=DB.mk.tpl||Object.keys(DB.tpls)[0];
 const draw=(t)=>{
  const m=fmtMsg(DB.tpls[t],k);
  modal('<div class="mh"><h2>Tin nhắn · '+esc(k.key)+'</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div>'
  +'<div class="pills" style="margin-bottom:10px">'+Object.keys(DB.tpls).map(x=>'<button class="pill '+(x===t?'on':'')+'" data-act="kMsgTpl" data-arg="'+esc(k.id)+':'+esc(x)+'">'+esc(DB.tnames[x]||x)+'</button>').join('')+'</div>'
  +'<div class="msg">'+esc(m)+'</div><button class="btn pri big" style="margin-top:11px" data-act="kMsgCopy" data-arg="'+esc(k.id)+':'+esc(t)+'">'+ic('copy','sm')+' Copy tin nhắn</button>');
 };
 draw(sel);
 DB._keymsg=(id,t)=>{const kk=findKey(id);if(kk)draw(t);};
}
function openKeyEdit(k){
 modal('<div class="mh"><h2 class="mono">'+esc(k.key)+'</h2><button class="tbtn" data-act="close">'+ic('close')+'</button></div>'
 +'<p class="muted">'+esc(k.goi||'')+' · tạo '+dfmt(k.ngay_tao)+' · '+(k.da_kich_hoat?'kích hoạt '+dfmt(k.ngay_kich_hoat):'chưa kích hoạt')+(k.don_hang?' · '+esc(k.don_hang):'')+'</p>'
 +'<div class="row"><div><label>Tên khách</label><input id="e_name" value="'+esc(k.ten||'')+'"></div>'
 +'<div><label>Giá</label><input id="e_price" value="'+esc(k.gia||'')+'"></div></div>'
 +'<label>Ghi chú</label><input id="e_note" value="'+esc(k.ghi_chu||'')+'">'
 +'<button class="btn pri big" style="margin-top:11px" data-act="kSave" data-arg="'+esc(k.id)+'">'+ic('save','sm')+' Lưu thông tin</button>'
 +'<label>Cộng thêm thời gian</label><div class="row"><input id="e_d" type="number" min="0" placeholder="+ ngày"><input id="e_h" type="number" min="0" placeholder="+ giờ"></div>'
 +'<button class="btn ok big" style="margin-top:8px" data-act="kExtend" data-arg="'+esc(k.id)+'">'+ic('clock','sm')+' Cộng thời gian</button>'
 +'<label>Thiết bị ('+((k.thiet_bi||[]).length)+') · '+esc(KLABEL[k.game||'all']||'')+'</label>'
 +((k.thiet_bi||[]).map(d=>'<div class="muted" style="margin-bottom:4px">'+ic('dot','xs')+' '+esc(d.ten_thiet_bi)+' · gọi cuối '+dfmt(d.lan_cuoi_goi)+(d.da_gan===false?' · chưa gắn':'')+'</div>').join('')||'<div class="muted">Chưa có</div>')
 +'<div class="row" style="margin-top:10px"><button class="btn" data-act="kResetDev" data-arg="'+esc(k.id)+'">Gỡ thiết bị</button>'
 +'<button class="btn" data-act="kRevoke" data-arg="'+esc(k.id)+'">Thu hồi kích hoạt</button></div>'
 +'<button class="btn bad big" style="margin-top:8px" data-act="kDel" data-arg="'+esc(k.id)+'">'+ic('trash','sm')+' Xoá key</button>');
}

/* thêm các action phụ thuộc modal vào dispatcher */
ACT.kMsgTpl=(v)=>{const a=String(v||'').split(':');if(DB._keymsg)DB._keymsg(a[0],a.slice(1).join(':'));};
ACT.kMsgCopy=(v)=>{const a=String(v||'').split(':');const k=findKey(a[0]);
 if(k)copyText(fmtMsg(DB.tpls[a.slice(1).join(':')],k),'tin nhắn');};
ACT.kSave=(id,el)=>withBtn(el,async()=>{
 const j=await post('/admin/api/keys/'+encodeURIComponent(id),{name:($('e_name')||{}).value,price:($('e_price')||{}).value,note:($('e_note')||{}).value});
 toast((j&&j.thong_bao)||'Đã lưu');closeModal();DB.keys=[];DB.keysAt=0;await vKeys(true);
});
ACT.kExtend=(id,el)=>withBtn(el,async()=>{
 const d=num(($('e_d')||{}).value),h=num(($('e_h')||{}).value);
 if(!d&&!h)return toast('Nhập số ngày hoặc giờ');
 const j=await post('/admin/api/keys/'+encodeURIComponent(id),{extend_days:d,extend_hours:h});
 toast((j&&j.thong_bao)||'Đã cộng thời gian');closeModal();DB.keys=[];DB.keysAt=0;await vKeys(true);
});
ACT.kResetDev=(id,el)=>withBtn(el,async()=>{
 if(!confirm('Gỡ thiết bị đã gắn? Khách sẽ gắn lại máy mới ở lần dùng đầu.'))return;
 const j=await post('/admin/api/keys/'+encodeURIComponent(id),{reset_device:1});
 toast((j&&j.thong_bao)||'Đã gỡ');closeModal();DB.keys=[];DB.keysAt=0;await vKeys(true);
});
ACT.kRevoke=(id,el)=>withBtn(el,async()=>{
 if(!confirm('Thu hồi kích hoạt? Key về trạng thái chưa dùng.'))return;
 const j=await post('/admin/api/keys/'+encodeURIComponent(id),{revoke_activation:1});
 toast((j&&j.thong_bao)||'Đã thu hồi');closeModal();DB.keys=[];DB.keysAt=0;await vKeys(true);
});
ACT.kDel=(id,el)=>withBtn(el,async()=>{
 if(!confirm('Xoá hẳn key này?'))return;
 const j=await post('/admin/api/keys/'+encodeURIComponent(id)+'/delete');
 toast((j&&j.thong_bao)||'Đã xoá');closeModal();DB.keys=[];DB.keysAt=0;await vKeys(true);
});

/* ─────────── 20. INPUT DEBOUNCE ─────────── */
let _t1=null,_t2=null,_t3=null;
function kfq(v){DB.kf.q=v;clearTimeout(_t1);_t1=setTimeout(()=>{
  const L=keyFilter();DB.kv=L;
  const c=document.querySelector('#v .fgroup .muted');
  renderKeyList(L.slice(0,DB.page),L);
  if(c)c.textContent=L.length+' key khớp bộ lọc';
},280);}
function lkq(v){DB.lk.q=v;clearTimeout(_t2);_t2=setTimeout(()=>{vLog();},380);}
function khq(v){DB.kfq.q=v;clearTimeout(_t3);_t3=setTimeout(()=>{vCustomers();},320);}

/* ─────────── 21. CLICK DISPATCH + BOOT ─────────── */
document.addEventListener('click',e=>{
 const el=e.target.closest('[data-act]');
 if(!el)return;
 const fn=ACT[el.dataset.act];
 if(!fn)return;
 e.preventDefault();
 fn(el.dataset.arg||'',el);
});
document.addEventListener('keydown',e=>{
 if(e.key==='Escape')closeModal();
 if((e.ctrlKey||e.metaKey)&&String(e.key).toLowerCase()==='k'){e.preventDefault();palette();}
});

async function boot(){
 let hasPw=true,ok=false;
 try{const r=await fetch('/admin/api/authinfo',{credentials:'same-origin'});if(r.ok){const j=await r.json();hasPw=!!j.has_password;ok=!!j.authed;CSRF=j.csrf||'';
  const ob=$('otpbox');if(ob)ob.classList.toggle('hide',!j.totp);}}catch(e){ok=false;}
 if(!ok){
  const w=$('lgwarn');if(w)w.classList.toggle('hide',hasPw);
  showLogin();return;
 }
 try{await loadBase();}catch(e){}
 const lg=$('login'),app=$('app');
 if(lg)lg.classList.add('hide');if(app)app.classList.remove('hide');
 let _th='light';try{_th=localStorage.getItem('paw_theme')||'light';}catch(e){}
 setTheme(_th==='dark'?'dark':'light');
 drawNav();
 try{const pr=await api('/admin/api/pays?brief=1');DB.pays=pr.cho_duyet?new Array(num(pr.cho_duyet)).fill(0):[];drawNav();}catch(e){}
 if(DB.pays.length)toast(DB.pays.length+' phiếu thanh toán CTV chờ duyệt');
 await go((location.hash||'').slice(1)||'cc');
}
document.addEventListener('keydown',e=>{
 const t=e.target,typing=t&&(/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)||t.isContentEditable);
 if((e.ctrlKey||e.metaKey)&&String(e.key).toLowerCase()==='k'){e.preventDefault();if(!$('app').classList.contains('hide'))palette();return;}
 if(typing||e.ctrlKey||e.metaKey||e.altKey||$('mdl')||$('app').classList.contains('hide'))return;
 if(e.key==='n'||e.key==='N'){e.preventDefault();qsOpen();}else if(e.key==='/'){e.preventDefault();palette();}
});
/* ═══ STUDIO 3 · LOGIC (bọc quanh hàm cũ, không đổi API) ═══ */
(function(){
 const $=id=>document.getElementById(id);
 /* 1. Ghim / thu gọn rail + đồng hồ + nút pin */
 const sh=$('app');
 try{if(localStorage.getItem('paw_pin')==='1')sh.classList.add('pin');}catch(e){}
 const tb=document.querySelector('.topbar'),sp=tb&&tb.querySelector('.sp');
 if(sp){
  const c=document.createElement('span');c.className='s3clock';c.id='s3clock';sp.after(c);
  const p=document.createElement('button');p.className='tbtn s3pin';p.title='Ghim thanh menu ([)';p.dataset.act='pin';p.innerHTML=ic('menu');tb.insertBefore(p,tb.firstChild);
  const tick=()=>{c.textContent=new Date().toLocaleString('vi-VN',{weekday:'short',hour:'2-digit',minute:'2-digit',second:'2-digit',hour12:false,timeZone:'Asia/Ho_Chi_Minh'});};tick();setInterval(tick,1000);
 }
 /* 2. Speed-dial: mọi thao tác hay dùng trong 1 chạm */
 const fab=document.createElement('div');fab.className='s3fab';fab.id='s3fab';
 fab.innerHTML='<button class="main" data-act="fab" aria-label="Thao tác nhanh">'+ic('plus','lg')+'</button><div class="dial">'
  +'<button data-act="fabdo" data-arg="qs">'+ic('bolt','sm')+'Bán key nhanh <kbd>N</kbd></button>'
  +'<button data-act="fabdo" data-arg="pal">'+ic('search','sm')+'Tìm / lệnh <kbd>/</kbd></button>'
  +'<button data-act="fabdo" data-arg="kl">'+ic('key','sm')+'Danh sách key <kbd>G K</kbd></button>'
  +'<button data-act="fabdo" data-arg="dh">'+ic('receipt','sm')+'Đơn chờ giao <kbd>G D</kbd></button>'
  +'<button data-act="fabdo" data-arg="bak">'+ic('download','sm')+'Tải backup</button>'
  +'<button data-act="fabdo" data-arg="rl">'+ic('refresh','sm')+'Tải lại <kbd>R</kbd></button></div>';
 document.body.appendChild(fab);
 const closeFab=()=>fab.classList.remove('open');
 Object.assign(ACT,{
  pin:()=>{sh.classList.toggle('pin');try{localStorage.setItem('paw_pin',sh.classList.contains('pin')?'1':'0');}catch(e){}},
  fab:()=>fab.classList.toggle('open'),
  fabdo:a=>{closeFab();({qs:qsOpen,pal:palette,kl:()=>go('kl'),dh:()=>go('dh'),bak:dlBak,rl:reload})[a]();},
  /* gia hạn nhanh ngay trên thẻ key */
  kExt:(a,el)=>withBtn(el,async()=>{
   const [i,d]=a.split(':'),k=DB.kv[+i];if(!k)return;
   const j=await post('/admin/api/keys/'+k.id,{extend_days:+d});
   if(j&&j.ok){toast('Đã cộng '+d+' ngày · '+k.key);DB.keysAt=0;await vKeys(true);}else toast((j&&j.thong_bao)||'Lỗi gia hạn');}),
  kCopy:a=>{const k=DB.kv[+a];if(k)copyText(k.key,'key');}
 });
 document.addEventListener('click',e=>{if(!e.target.closest('#s3fab'))closeFab();
  const kk=e.target.closest('#klist .k');if(kk){copyText(kk.textContent.trim(),'key');}});
 /* 3. Bọc renderKeyList: màu trạng thái, chip còn-lại, nút gia hạn nhanh */
 const _rk=renderKeyList;
 renderKeyList=function(vis,L){
  _rk(vis,L);
  document.querySelectorAll('#klist>.li').forEach(li=>{
   const cb=li.querySelector('.ck'),i=cb?+cb.dataset.arg:-1,k=DB.kv[i];if(!k)return;
   const st=String(k.trang_thai||'');
   li.classList.add(st==='hoạt động'?'s-ok':st==='khóa'?'s-ban':st==='hết hạn'?'s-exp':'s-idle');
   const top=li.querySelector('.li-top');
   if(k.da_kich_hoat&&k.ngay_het_han&&st!=='khóa'){
    const d=Math.ceil((Date.parse(k.ngay_het_han)-Date.now())/864e5);
    if(!isNaN(d)){const s=document.createElement('span');s.className='s3left'+(d<=0?' b':d<=3?' w':'');
     s.textContent=d<=0?'Hết hạn':'Còn '+d+' ngày';top.appendChild(s);}
   }
   const bt=li.querySelector('.btns');
   if(bt&&st!=='khóa')bt.insertAdjacentHTML('beforeend','<button class="btn sm s3x" data-act="kExt" data-arg="'+i+':7" title="Cộng 7 ngày">+7n</button><button class="btn sm s3x" data-act="kExt" data-arg="'+i+':30" title="Cộng 30 ngày">+30n</button>');
  });
 };
 /* 4. Nhớ trang đang xem qua URL #hash (F5 không về Tổng quan) */
 const _go=go;
 go=async function(id){await _go(id);try{history.replaceState(null,'','#'+CUR);}catch(e){}};
 /* 5. Phím tắt kiểu Gmail: G rồi chữ cái đi tới trang; R tải lại; [ ghim menu */
 let gT=0;const MAP={o:'ov',m:'mon',h:'hu',x:'md5',s:'sunwin',b:'mk',d:'dh',c:'kh',k:'kl',l:'lk',t:'ctv',p:'pkg',e:'set',u:'sec'};
 document.addEventListener('keydown',e=>{
  const t=e.target;if(/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)||e.ctrlKey||e.metaKey||e.altKey||$('mdl')||sh.classList.contains('hide'))return;
  const k=e.key.toLowerCase();
  if(gT&&Date.now()-gT<1200&&MAP[k]){gT=0;e.preventDefault();go(MAP[k]);return;}
  if(k==='g'){gT=Date.now();toast('G → O tổng quan · K key · D đơn · B bán · T CTV');}
  else if(k==='r'){e.preventDefault();reload();}
  else if(k==='['){ACT.pin();}
 });
})();

/* ═══ STUDIO 3.5 · TRUNG TÂM CHỈ HUY + RADAR HẾT HẠN ═══ */
(function(){
 async function loadKeys(f){if(f||!DB.keys.length||Date.now()-DB.keysAt>60000){const j=await api('/admin/api/keys');DB.keys=(j.keys||[]).filter(k=>k.loai!=='admin');DB.keysAt=Date.now();}return DB.keys;}
 function left(k){if(!k.da_kich_hoat||!k.ngay_het_han||k.trang_thai==='khóa')return null;const d=Math.ceil((Date.parse(k.ngay_het_han)-Date.now())/864e5);return isNaN(d)?null:d;}
 function buckets(){const B={x:[],a:[],b:[],c:[]};(DB.keys||[]).forEach(k=>{const d=left(k);if(d===null)return;
  if(d<=0)B.x.push(k);else if(d<=3)B.a.push(k);else if(d<=7)B.b.push(k);else if(d<=14)B.c.push(k);});
  Object.values(B).forEach(a=>a.sort((p,q)=>Date.parse(p.ngay_het_han)-Date.parse(q.ngay_het_han)));return B;}
 function badge(){const B=buckets();DB.nb=DB.nb||{};DB.nb.rd=B.a.length+B.x.length;drawNav();}

 /* ── TRUNG TÂM CHỈ HUY ── */
 function autoRow(b){
 const a=b.cau_auto||{},st=a.state||{},sc=a.stat||{};
 if(!st.du_lieu)return '<div class="cs-box"><b>'+esc(b.ten||'Bàn')+'</b><div class="muted">'+esc(st.ghi_chu||'Đang chờ đủ dữ liệu để phân tích…')+'</div></div>';
 const cls=/ỔN/.test(st.trang_thai||'')?'ok':/GÃY/.test(st.trang_thai||'')?'bad':'warn',cl=st.con_lai;
 const ph=st.phia?'<b style="color:var(--'+(st.phia==='TAI'?'tai':'xiu')+')">→ '+(st.phia==='TAI'?'TÀI':'XỈU')+'</b>':'<b class="muted">→ CHỜ</b>';
 const kt=(st.cau_ke_tiep||[]).slice(0,2).map(x=>esc(x.ten)+' '+Math.round(num(x.ty_le)*100)+'%').join(' · ');
 const real=sc.tong?'Đúng thật: <b>'+num(sc.dung)+'/'+num(sc.tong)+'</b> ('+sc.ty_le+'%, khoảng tin cậy '+sc.lo+'–'+sc.hi+'%)'+(sc.gan?' · '+sc.gan_dung+'/'+sc.gan+' lần gần nhất':''):'Chưa có kèo nào được chấm — hệ thống đang chờ cầu đủ rõ';
 return '<div class="cs-box '+cls+'"><div class="cs-t"><b>'+esc(b.ten||'Bàn')+'</b><span class="muted">phiên '+num(b.phien_hien_tai+1)+'</span><span class="mpill '+cls+'"><i></i>'+esc(st.trang_thai||'')+'</span> '+ph+'</div>'
  +'<div class="muted">'+esc(st.ten||'')+(st.tuoi?' · đã chạy '+num(st.tuoi)+' phiên':'')+(cl?' · lịch sử còn chạy thêm ~'+cl.trung_vi+' phiên':'')+(kt?' · gãy thường sang: '+kt:'')+'</div>'
  +'<div class="muted">'+real+'</div></div>';
}
async function vCC(auto){
  const ov=await api('/admin/api/overview');DB.ov=ov;await loadKeys(!auto);
  let pays=[];try{const r=await api('/admin/api/pays');pays=r.cho_duyet||[];DB.pays=pays;}catch(e){}
  const B=buckets(),h=new Date().getHours(),hi=h<11?'Chào buổi sáng':h<14?'Chào buổi trưa':h<18?'Chào buổi chiều':'Chào buổi tối';
  const ban=ov.ban||[],bad=ban.filter(b=>b.loi),calls=num(ov.luot_goi_hu)+num(ov.luot_goi_md5)+num(ov.luot_goi_sunwin);
  const kp=(n,l,a)=>'<button class="cc-kpi" data-act="go" data-arg="'+a+'"><b>'+num(n).toLocaleString('vi-VN')+'</b><small>'+l+'</small></button>';
  const tasks=[];
  if(B.x.length)tasks.push(['b','alert',B.x.length+' key đã hết hạn','Mở Radar để gia hạn / nhắn khách','rd']);
  if(B.a.length)tasks.push(['w','clock',B.a.length+' key hết hạn trong 3 ngày','Cơ hội chốt gia hạn sớm','rd']);
  if(pays.length)tasks.push(['w','wallet',pays.length+' phiếu thanh toán CTV chờ duyệt','Duyệt tay để mở lại key cho CTV','ctv']);
  if(bad.length)tasks.push(['b','alert',bad.length+' bàn đang lỗi dữ liệu','Vào Trung tâm giám sát kiểm tra','mon']);
  const idle=(DB.keys||[]).filter(k=>k.trang_thai==='chưa kích hoạt').length;
  if(idle)tasks.push(['','key',idle+' key chưa kích hoạt','Nhắc khách kích hoạt tại /makey','kl']);
  const days=[];for(let i=0;i<14;i++)days.push(0);
  (DB.keys||[]).forEach(k=>{const d=left(k);if(d!==null&&d>=0&&d<14)days[d]++;});
  const mx=Math.max(1,...days),
   hist=days.map((n,i)=>'<div class="'+(i===0?'now':i<4?'hot':'')+'" title="'+n+' key"><span>'+(n||'')+'</span><i style="height:'+Math.max(3,Math.round(n/mx*70))+'px"></i><span>'+(i===0?'nay':'+'+i)+'</span></div>').join('');
  const tiles=[['mk','plus','Bán key'],['dh','receipt','Đơn hàng'],['kl','key','Danh sách key'],['rd','clock','Radar hạn'],['kh','users','Khách hàng'],['ctv','shield','CTV'],['mon','chart','Giám sát'],['set','gear','Cài đặt']]
   .map(t=>'<button class="cc-tile" data-act="go" data-arg="'+t[0]+'">'+ic(t[1],'lg')+t[2]+'</button>').join('');
  const bd=ban.map(b=>'<span class="mpill '+(b.loi?'bad':'ok')+'"><i></i>'+esc(b.ten||b.name||b.code||b.ma||'Bàn')+'</span>').join('');
  $('v').innerHTML=
   '<div class="cc-hero"><h2>'+hi+', Admin</h2><p>'+new Date().toLocaleDateString('vi-VN',{weekday:'long',day:'2-digit',month:'2-digit',year:'numeric'})+' · hệ thống '+(bad.length?'<b>có '+bad.length+' bàn lỗi</b>':'ổn định')+'</p>'
   +'<div class="cc-kpis">'+kp(ov.so_key,'Tổng key','kl')+kp(ov.dang_hoat_dong,'Đang hoạt động','kl')+kp(B.a.length+B.b.length,'Sắp hết hạn ≤7 ngày','rd')+kp(ov.het_han,'Đã hết hạn','rd')+kp(calls,'Lượt gọi API','mon')+'</div></div>'
   +'<div class="cc-grid"><div class="card"><div class="card-h"><h2 class="sp">Việc cần làm hôm nay</h2></div>'
   +(tasks.length?tasks.map(t=>'<button class="cc-task '+t[0]+'" data-act="go" data-arg="'+t[4]+'"><span class="dotx">'+ic(t[1],'sm')+'</span><span class="sp"><b>'+esc(t[2])+'</b><small>'+esc(t[3])+'</small></span>'+ic('next','sm')+'</button>').join(''):'<div class="rd-empty">Không có việc tồn đọng. Mọi thứ đang ổn.</div>')+'</div>'
   +'<div class="card"><div class="card-h"><h2 class="sp">Key hết hạn 14 ngày tới</h2></div><div class="cc-hist">'+hist+'</div><p class="muted mt10">Cột đỏ = hôm nay, vàng = 3 ngày tới. Bấm KPI "Sắp hết hạn" để xử lý.</p></div></div>'
   +'<div class="card" style="margin-top:14px"><div class="card-h"><span class="hi">'+ic('spark','sm')+'</span><h2 class="sp">Auto phân tích cầu · tự chấm điểm</h2><span class="tag act">chạy ngầm mỗi phiên</span></div>'+ban.map(autoRow).join('')+'<p class="muted" style="font-size:11.5px">Mỗi phiên mới hệ thống tự đo trạng thái cầu, tự đối chiếu kết quả thật và lưu bảng điểm. Con số "đúng thật" là thước đo duy nhất đáng tin — nếu quanh 50% nghĩa là cầu chưa tạo được lợi thế.</p></div>'
   +'<div class="card" style="margin-top:14px"><div class="card-h"><h2 class="sp">Tình trạng bàn</h2><button class="btn sm" data-act="reload">'+ic('refresh','sm')+' Làm mới</button></div><div class="mon-strip">'+(bd||'<span class="muted">Chưa có dữ liệu bàn</span>')+'</div></div>'
   +'<div class="card" style="margin-top:14px"><div class="card-h"><h2 class="sp">Lối tắt</h2></div><div class="cc-tiles">'+tiles+'</div></div>';
  every(10000,async()=>{if(CUR==='cc')try{await vCC(true);}catch(e){}});setAuto(true);badge();
 }

 /* ── RADAR HẾT HẠN ── */
 async function vRadar(){
  await loadKeys(true);const B=buckets(),all=[].concat(B.x,B.a,B.b,B.c);DB.kv=all;
  const secs=[['x','b','Đã hết hạn','Gia hạn lại để giữ khách'],['a','w','Hết hạn trong 3 ngày','Nhắn khách ngay'],['b','o','Còn 4–7 ngày','Nhắc sớm'],['c','o','Còn 8–14 ngày','Theo dõi']];
  $('v').innerHTML='<div class="card tight"><div class="mon-strip" style="margin:0">'+secs.map(s=>'<span class="mpill '+(s[1]==='b'?'bad':s[1]==='w'?'warn':'ok')+'"><i></i>'+s[2]+': '+B[s[0]].length+'</span>').join('')+'</div></div>'
  +secs.map(s=>'<div class="rd-sec"><div class="rd-h"><h2>'+s[2]+'</h2><span class="muted sp">'+s[3]+'</span>'
   +(B[s[0]].length?'<button class="btn sm s3x" data-act="rdAll" data-arg="'+s[0]+':7">Cộng cả nhóm +7n</button><button class="btn sm s3x" data-act="rdAll" data-arg="'+s[0]+':30">+30n</button>':'')+'</div>'
   +(B[s[0]].length?B[s[0]].map(k=>{const i=all.indexOf(k),d=left(k);
    return '<div class="rd-row '+s[1]+'"><span class="k" data-act="kCopy" data-arg="'+i+'">'+esc(k.key)+'</span><span class="who">'+esc(k.ten||'Khách lẻ')+' · '+esc(k.goi||'—')+'</span><span class="s3left '+(d<=0?'b':d<=3?'w':'')+'">'+(d<=0?'Hết hạn':'Còn '+d+' ngày')+'</span>'
    +'<span class="btns"><button class="btn sm pri" data-act="kMsg" data-arg="'+i+'">'+ic('msg','sm')+' Nhắn</button><button class="btn sm s3x" data-act="rdExt" data-arg="'+i+':7">+7n</button><button class="btn sm s3x" data-act="rdExt" data-arg="'+i+':30">+30n</button><button class="btn sm" data-act="kEdit" data-arg="'+i+'">'+ic('edit','sm')+'</button></span></div>';}).join('')
    :'<div class="rd-empty">Trống</div>')+'</div>').join('');
  badge();
 }
 Object.assign(ACT,{
  rdExt:(a,el)=>withBtn(el,async()=>{const [i,d]=a.split(':'),k=DB.kv[+i];if(!k)return;
   const j=await post('/admin/api/keys/'+k.id,{extend_days:+d});if(j&&j.ok){toast('Đã cộng '+d+' ngày · '+k.key);await vRadar();}else toast((j&&j.thong_bao)||'Lỗi gia hạn');}),
  rdAll:(a,el)=>withBtn(el,async()=>{const [g,d]=a.split(':'),L=buckets()[g]||[];if(!L.length)return;
   if(!confirm('Cộng '+d+' ngày cho '+L.length+' key trong nhóm này?'))return;
   let ok=0;for(const k of L){try{const j=await post('/admin/api/keys/'+k.id,{extend_days:+d});if(j&&j.ok)ok++;}catch(e){}}
   toast('Đã gia hạn '+ok+'/'+L.length+' key');await vRadar();})
 });
 VIEWS.cc={t:'Hôm nay',s:'Việc cần làm · cảnh báo · lối tắt',g:'ĐIỀU HÀNH',i:'bolt',r:vCC};
 VIEWS.rd={t:'Radar hạn',s:'Key sắp hết hạn · gia hạn hàng loạt',g:'KEY',i:'alert',r:vRadar};
 const o=VIEWS.ov;delete VIEWS.ov;VIEWS.ov=o;           /* Hôm nay đứng trước Tổng quan */
 TABS[0]='cc';
 /* Phím tắt mới: G C = chỉ huy, G H đổi thành G R = radar */
 document.addEventListener('keydown',e=>{if(e.key.toLowerCase()==='a'&&!e.ctrlKey&&!e.metaKey&&!/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)&&!$('mdl')&&$('app')&&!$('app').classList.contains('hide')&&CUR!=='rd'&&window.__g&&Date.now()-window.__g<1200){window.__g=0;go('rd');}
  if(e.key.toLowerCase()==='g')window.__g=Date.now();});
 /* nạp sẵn huy hiệu radar sau khi đăng nhập */
 setTimeout(function t(){if($('app')&&!$('app').classList.contains('hide')){loadKeys().then(badge).catch(()=>{});}else setTimeout(t,1500);},1500);
})();

boot();
</script>
</body></html>
"""
@app.route("/admin", methods=["GET"])
def admin_page():
    r = make_response(ADMIN_HTML, 200)
    r.headers["Content-Type"] = "text/html; charset=utf-8"; r.headers["Cache-Control"] = "no-store"
    return r

# ═══════════════════════════════════════════════════════════════════════════════
#  CTV PORTAL — TRANG LÀM VIỆC RIÊNG CHO CỘNG TÁC VIÊN (/ctv)
# ═══════════════════════════════════════════════════════════════════════════════
CTIV_HTML = r"""<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0b0d14">
<title>PAW · Kênh CTV</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
:root{--mono:ui-monospace,Menlo,Consolas,monospace}
html{background:#07080d;color:#eef0f7;font:14px/1.5 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-text-size-adjust:100%;color-scheme:dark}
.skel{height:60px;border-radius:14px;margin-bottom:10px;background:linear-gradient(90deg,#151823,#1c2030,#151823);background-size:200% 100%;animation:sh 1.2s infinite}@keyframes sh{to{background-position:-200% 0}}
.bars{display:flex;align-items:flex-end;gap:5px;height:90px}.bars div{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;font-size:10px;color:#666e88;gap:3px}.bars i{display:block;width:100%;border-radius:5px 5px 2px 2px;background:linear-gradient(180deg,#7c8cff,#5b6cff);min-height:3px}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
body{min-height:100vh;background:#07080d}
button{font:inherit;color:inherit;border:0;background:none;cursor:pointer}
input{font:inherit;color:#eef0f7;background:#151823;border:1.5px solid #232838;border-radius:12px;padding:11px 13px;width:100%;outline:none}
input:focus{border-color:#7c8cff;box-shadow:0 0 0 3px rgba(124,140,255,.14)}
label{display:block;font-size:10.5px;font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:#666e88;margin:14px 0 6px}
.hide{display:none!important}.mut{color:#666e88;font-size:12.5px}.mono{font-family:var(--mono)}
h1{font-size:20px;font-weight:900;letter-spacing:-.02em}h2{font-size:15px;font-weight:800}
svg.i{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;vertical-align:-4px}
.main{padding:18px 14px 50px;max-width:760px;margin:0 auto}
.card{background:#0e1018;border:1px solid #232838;border-radius:16px;padding:16px;margin-bottom:12px}
.row{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:7px;padding:10px 15px;border-radius:12px;background:#1c2030;font-weight:700;font-size:13.5px;border:1px solid #232838}
.btn:active{transform:scale(.97)}
.btn.pri{background:linear-gradient(135deg,#5b6cff,#7c8cff);color:#fff;border-color:transparent}
.btn.ok{background:rgba(53,224,161,.13);color:#35e0a1;border-color:transparent}
.btn.bad{background:rgba(255,107,129,.13);color:#ff6b81;border-color:transparent}
.btn.big{width:100%;padding:14px;font-size:15px}.btn.sm{padding:7px 11px;font-size:12.5px;border-radius:10px}
@keyframes spin{to{transform:rotate(360deg)}}
.btn.loading,.btn[disabled]{opacity:.55;pointer-events:none}
.btn.loading::before{content:'';width:14px;height:14px;border:2px solid currentColor;border-top-color:transparent;border-radius:50%;animation:spin .7s linear infinite;flex-shrink:0}
@keyframes fadein{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.card,.kr,.kpi{animation:fadein .25s ease}
.pill{display:inline-flex;padding:3px 9px;border-radius:99px;font-size:11px;font-weight:800;background:#1c2030;color:#a2a9c0}
.pill.act{background:rgba(53,224,161,.13);color:#35e0a1}.pill.ban{background:rgba(255,107,129,.13);color:#ff6b81}
.pill.exp{background:rgba(255,194,71,.13);color:#ffc247}.pill.idle{background:rgba(124,140,255,.14);color:#7c8cff}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(105px,1fr));gap:10px;margin-bottom:12px}
.kpi{background:#0e1018;border:1px solid #232838;border-radius:14px;padding:13px}.kpi b{display:block;font-size:23px;font-weight:900}.kpi span{font-size:11px;color:#666e88;font-weight:700}
.msg{white-space:pre-wrap;word-break:break-word;background:#151823;border:1px dashed #232838;border-radius:14px;padding:14px;font-size:13.5px;line-height:1.6}
.kr{padding:13px;border-radius:14px;background:#0e1018;border:1px solid #232838;margin-bottom:9px}
.kr .t{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.kr .k{font-family:var(--mono);font-weight:800;font-size:13.5px}
.kr .m{display:flex;gap:12px;flex-wrap:wrap;font-size:12px;color:#666e88;margin-top:4px}.kr .m b{color:#a2a9c0}
.kr .a{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}
#toast{position:fixed;left:50%;bottom:26px;transform:translateX(-50%);z-index:120;background:#eef0f7;color:#07080d;padding:10px 18px;border-radius:99px;font-weight:800;font-size:13px;display:none;box-shadow:0 8px 30px rgba(0,0,0,.4)}
.chips{display:flex;gap:6px;flex-wrap:wrap}
.chip{padding:6px 11px;border-radius:99px;background:#151823;border:1px solid #232838;font-size:12px;font-weight:700;color:#a2a9c0}
.chip.on{background:rgba(124,140,255,.14);border-color:#7c8cff;color:#7c8cff}
.tabs{display:flex;gap:8px;margin-bottom:14px}
.tabs button{flex:1;padding:12px 6px;border-radius:12px;background:#151823;border:1px solid #232838;font-weight:800;font-size:13px;color:#a2a9c0}
.tabs button.on{background:rgba(124,140,255,.14);border-color:#7c8cff;color:#7c8cff}
.tabs{overflow-x:auto;scrollbar-width:none}.tabs::-webkit-scrollbar{display:none}.tabs button{white-space:nowrap;flex:1 0 auto;padding:12px 12px}
.tk{position:relative;border-radius:22px;overflow:hidden;background:#0e1018;border:1px solid #2a3050;margin-bottom:12px;box-shadow:0 10px 40px rgba(91,108,255,.2)}
.tk .hd{padding:16px;background:linear-gradient(135deg,#4a5bff,#8a5bff 60%,#b06bff);color:#fff;display:flex;align-items:center;gap:12px}
.tk .hd .lg{width:42px;height:42px;border-radius:13px;background:rgba(255,255,255,.2);display:grid;place-items:center;font-weight:900;font-size:19px;flex-shrink:0}
.tk .hd small{display:block;font-size:10px;letter-spacing:.14em;opacity:.85;font-weight:800;text-transform:uppercase}
.tk .hd b{font-family:var(--mono);font-size:17px;letter-spacing:.05em}
.tk .hd .pill{margin-left:auto;flex-shrink:0}
.tk .amt{text-align:center;padding:18px 16px 4px}.tk .amt span{font-size:10.5px;font-weight:800;letter-spacing:.12em;color:#666e88;text-transform:uppercase}
.tk .amt b{display:block;font-size:36px;font-weight:900;letter-spacing:-.02em;background:linear-gradient(135deg,#8c9bff,#35e0a1);-webkit-background-clip:text;background-clip:text;color:transparent}
.tk .amt em{font-style:normal;font-size:12px;color:#666e88;font-weight:700}
.tk .cut{position:relative;height:22px;margin:10px 0}.tk .cut::before{content:'';position:absolute;left:20px;right:20px;top:50%;border-top:2px dashed #2a3050}
.tk .cut i{position:absolute;top:0;width:22px;height:22px;border-radius:50%;background:#07080d;border:1px solid #2a3050}.tk .cut i:first-child{left:-12px}.tk .cut i:last-child{right:-12px}
.tk .qr{width:240px;max-width:78%;margin:0 auto;padding:12px;border-radius:18px;background:#fff;box-shadow:0 6px 24px rgba(0,0,0,.4)}
.tk .qr .qh{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px;font-weight:900;font-size:14px;color:#00695c}.tk .qr .qh em{font-style:normal;color:#c8102e;font-size:12px;letter-spacing:.04em}
.tk .qr img{width:100%;display:block;border-radius:6px}
.tk .rows{padding:10px 16px 6px}
.tk .r{display:flex;align-items:center;gap:8px;padding:10px 0;border-bottom:1px solid #1c2030}.tk .r:last-child{border:0}
.tk .r span{flex:0 0 86px;font-size:10.5px;font-weight:800;color:#666e88;text-transform:uppercase;letter-spacing:.06em}.tk .r b{flex:1;word-break:break-all;font-size:13.5px}
.tk .r b.big{font-family:var(--mono);font-size:15px;color:#8c9bff}
.tk .ft{padding:6px 16px 16px}
.stp{display:flex;gap:6px;margin:14px 16px 6px}.stp div{flex:1;text-align:center;font-size:10.5px;font-weight:800;color:#666e88}
.stp div i{display:grid;place-items:center;width:28px;height:28px;margin:0 auto 5px;border-radius:50%;background:#151823;border:1.5px solid #232838;font-style:normal;font-size:12px}
.stp .on{color:#8c9bff}.stp .on i{background:rgba(124,140,255,.18);border-color:#7c8cff}
.stp .done{color:#35e0a1}.stp .done i{background:rgba(53,224,161,.16);border-color:#35e0a1}
.warn{border-radius:14px;padding:12px 14px;font-size:12.5px;line-height:1.55;background:rgba(255,194,71,.1);border:1px solid rgba(255,194,71,.3);color:#ffc247;margin:0 16px 12px}
.warn.bad{background:rgba(255,107,129,.1);border-color:rgba(255,107,129,.35);color:#ff6b81}
</style></head><body>
<div id="toast"></div>
<div id="login" class="hide" style="min-height:100vh;display:grid;place-items:center;padding:20px"><div style="width:100%;max-width:350px;text-align:center">
 <div style="width:56px;height:56px;border-radius:16px;margin:0 auto 14px;background:linear-gradient(135deg,#5b6cff,#b06bff);display:grid;place-items:center;color:#fff;font-weight:900;font-size:24px">C</div>
 <h1>PAW · Kênh CTV</h1><p class="mut" style="margin-top:4px">Đăng nhập tài khoản cộng tác viên</p>
 <div class="card" style="text-align:left;margin-top:16px"><label style="margin-top:0">Tên đăng nhập</label><input id="lu" autocomplete="username"><br><label>Mật khẩu</label><input id="lp" type="password" autocomplete="current-password" onkeydown="if(event.key==='Enter')login()"><br><br>
 <button class="btn pri big" onclick="login()">Đăng nhập</button></div></div></div>

<div id="app" class="main hide">
 <div style="display:flex;align-items:center;margin-bottom:14px"><div style="flex:1"><h1 id="hi"></h1><span class="mut">Kênh cộng tác viên</span></div><button class="btn sm" onclick="location.href='/ctv/logout'">Đăng xuất</button></div>
 <div class="tabs"><button id="tab_ov" class="on" onclick="tab('ov')">📊 Tổng quan</button><button id="tab_mk" onclick="tab('mk')">🎫 Tạo key</button><button id="tab_kl" onclick="tab('kl')">🔑 Key</button><button id="tab_od" onclick="tab('od')">🧾 Đơn & bill</button><button id="tab_pay" onclick="tab('pay')">💳 Thanh toán</button></div>
 <div id="v"></div>
</div>
<script>
const P={copy:'<rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/>',key:'<path d="m21 2-2 2m-7.6 7.6a5.5 5.5 0 1 1-7.8 7.8 5.5 5.5 0 0 1 7.8-7.8zm0 0L15.5 7.5m0 0 3 3L22 7l-3-3"/>'};
const ic=n=>`<svg class="i" viewBox="0 0 24 24">${P[n]||''}</svg>`;
const $=id=>document.getElementById(id);
const esc=s=>String(s??'').replace(/[&<>\"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;'}[c]));
const pillSt=t=>({'hoạt động':'act','khóa':'ban','hết hạn':'exp','chưa kích hoạt':'idle'}[t]||'');
document.addEventListener('keydown',e=>{if(e.key==='Escape'){const m=document.querySelector('[data-modal]');if(m)m.remove()}});
function toast(m){const t=$('toast');t.textContent=m;t.style.display='block';clearTimeout(t._h);t._h=setTimeout(()=>t.style.display='none',2200)}
function cp(t,l){const ok=()=>toast('Đã copy '+(l||''));if(navigator.clipboard&&isSecureContext)navigator.clipboard.writeText(t).then(ok).catch(()=>fb(t,ok));else fb(t,ok)}
function fb(t,ok){const a=document.createElement('textarea');a.value=t;a.style.cssText='position:fixed;opacity:0';document.body.appendChild(a);a.select();try{document.execCommand('copy');ok()}catch(e){toast('Không copy được')}a.remove()}
async function api(p,o={}){const r=await fetch(p,{headers:{'Content-Type':'application/json'},credentials:'same-origin',...o});
 if(r.status===401){showLogin();throw 0}
 let j;try{j=await r.json()}catch(e){toast('Server trả mã '+r.status);throw 0}return j}
const post=(p,b)=>api(p,{method:'POST',body:JSON.stringify(b||{})});
let ME={},PK={},KEYS=[],CUR='ov';
function debtCard(c,mini){if(!c)return '';const bad=c.khoa_tao_key;
 return `<div class="card" style="border-color:${c.thu_hoi?'#ff6b81':bad?'#ff6b81':c.no_k?'#ffc247':'#232838'}"><h2>💰 Công nợ với admin</h2>
  <div class="chips" style="margin-top:10px"><span class="chip ${c.no_k?'':'on'}" style="font-size:13px">Đang nợ <b>${c.no_k}K</b></span><span class="chip">Hạn mức ${c.han_muc_k}K · còn được nợ ${c.con_duoc_no_k}K</span>${c.cho_duyet?'<span class="chip" style="color:#ffc247">⏳ chờ admin duyệt</span>':''}${c.don_chua_bill?`<span class="chip" style="color:#ff6b81">🧾 ${c.don_chua_bill} đơn chưa gửi bill</span>`:''}</div>
  <p class="mut" style="margin-top:10px">${c.thu_hoi?'<b style="color:#ff6b81">🔒 '+esc(c.ly_do)+'</b>':bad?'<b style="color:#ff6b81">⛔ '+esc(c.ly_do)+'</b>':'Tạo key trước, <b>thanh toán cho admin trong khung '+esc(c.khung_thu_tien)+'</b> mỗi ngày. Quá '+esc(c.chot||'22:00')+' còn nợ mà chưa báo thanh toán → <b>tự động thu hồi toàn bộ key + khóa chức năng</b>.'}</p>
  ${!mini&&c.no_k?`<button class="btn pri big" style="margin-top:12px" onclick="tab('pay')">💳 Thanh toán ngay</button>`:''}</div>`}
function showLogin(){$('app').classList.add('hide');$('login').classList.remove('hide')}
async function login(){const btn=document.querySelector('#login .btn.big');if(btn)btn.classList.add('loading');
 try{const j=await post('/ctv/login',{username:$('lu').value.trim(),password:$('lp').value});if(j.ok)start();else toast(j.thong_bao||'Sai tài khoản')}catch(e){}
 finally{const b=document.querySelector('#login .btn.big');if(b)b.classList.remove('loading')}}
function tab(t){CUR=t;clearInterval(PAYT);['ov','mk','kl','od','pay'].forEach(x=>$('tab_'+x).classList.toggle('on',x===t));({ov:ovView,mk:mkView,kl:()=>{klRenderIn()},od:odView,pay:payView})[t]()}
async function start(){$('login').classList.add('hide');$('app').classList.remove('hide');
 const j=await api('/ctv/api/overview');ME=j;PK={};(j.goi_duoc_ban||[]).forEach(p=>PK[p.id]=p);
 $('hi').textContent='👋 '+(j.ten||'CTV');klFetch();ovView()}
async function klFetch(){try{const j=await api('/ctv/api/keys');KEYS=j.keys||[];if(CUR==='kl')klRenderIn()}catch(e){}}
async function ovView(){const j=await api('/ctv/api/overview');ME=j;
 $('v').innerHTML=debtCard(j.cong_no)+`<div class="kpis">
  <div class="kpi"><b>${j.hom_nay_da_tao||0}${j.cap_key_ngay?`<small style="font-size:13px;color:#666e88">/${j.cap_key_ngay}</small>`:''}</b><span>Key hôm nay</span></div>
  <div class="kpi"><b>${j.tong_key??'…'}</b><span>Tổng key đã tạo</span></div>
  <div class="kpi"><b>${j.da_kich_hoat??'…'}</b><span>Khách đã kích hoạt</span></div>
  <div class="kpi"><b>${j.dang_hoat_dong??'…'}</b><span>Đang chạy</span></div>
  <div class="kpi"><b>${j.het_han??'…'}</b><span>Hết hạn</span></div></div>
 <div class="card"><h2>Key tạo 7 ngày gần nhất</h2><div class="bars" style="margin-top:10px">${(()=>{const m={};(KEYS||[]).forEach(k=>{const d=String(k.ngay_tao||'').slice(5,10);m[d]=(m[d]||0)+1});const out=[];for(let i=6;i>=0;i--){const t=new Date(Date.now()-i*864e5+252e5),d=String(t.getUTCMonth()+1).padStart(2,'0')+'-'+String(t.getUTCDate()).padStart(2,'0');out.push([d,m[d]||0])}const mx=Math.max(1,...out.map(x=>x[1]));return out.map(([d,n])=>`<div><b style="color:#a2a9c0;font-size:10.5px">${n||''}</b><i style="height:${Math.round(n/mx*75)}%"></i><span>${d.slice(3)}</span></div>`).join('')})()}</div></div>
 <div class="card"><h2>Quyền của bạn</h2><div class="chips" style="margin-top:10px">
  ${j.quyen.create_key?'<span class="chip on">🎫 Tạo key</span>':'<span class="chip">⛔ Không được tạo key</span>'}
  ${j.quyen.lock_key?'<span class="chip on">🔒 Khóa/mở key mình tạo</span>':''}
  ${j.quyen.extend_key?'<span class="chip on">⏱ Cộng hạn key mình tạo</span>':''}
  ${j.quyen.custom_price?'<span class="chip on">💰 Tự nhập giá</span>':'<span class="chip">💰 Giá theo gói</span>'}
  ${j.quyen.see_calls?'<span class="chip on">📞 Xem lượt gọi API</span>':''}</div>
  <p class="mut" style="margin-top:10px">Gói được bán: <b>${PK&&Object.keys(PK).length?Object.values(PK).map(p=>esc((p.icon||'')+' '+p.name)).join(' · '):'—'}</b></p></div>
 <div class="card"><h2>Nội quy</h2><p class="mut" style="margin-top:6px">• Mỗi key BẮT BUỘC ghi tên khách hàng.<br>• Key tạo ra gắn với tài khoản CTV của bạn, admin theo dõi đầy đủ.<br>• 1 key = 1 thiết bị · hạn tính từ lúc khách kích hoạt.<br>• Sai phạm → tài khoản bị khóa, mất quyền bán.</p></div>`}
function mkView(){const pkList=Object.values(PK);
 $('v').innerHTML=`${debtCard(ME.cong_no,1)}<div class="card"><h2>🎫 Tạo key cho khách</h2>${pkList.length?'':'<p class="mut" style="margin-top:8px">Chưa được cấp gói nào — liên hệ admin.</p>'}
  <label style="margin-top:10px">Chọn gói</label>
  <div class="chips">${pkList.map(p=>`<button class="chip optpk" data-pid="${p.id}" onclick="mkSel('${p.id}')">${esc(p.icon||'')} ${esc(p.name)} · ${esc(p.price||'?')} ${({lc79:'🎲 LC79',sunwin:'🍒 Sunwin',all:'♾️ Tất cả'})[(p.game||'all')]||''}</button>`).join('')}</div>
  <div id="mkform" class="hide">
   <label>👤 Tên khách hàng — BẮT BUỘC</label><input id="k_name" placeholder="VD: Anh Tú">
   <div class="row"><div><label>Số lượng key</label><input id="k_n" type="number" value="1" min="1" max="50"></div>
   <div><label>Giá bán ${ME.quyen&&ME.quyen.custom_price?'(được phép đổi giá)':'(theo gói)'}</label><input id="k_price" ${ME.quyen&&ME.quyen.custom_price?'':'disabled'}></div></div>
   <label>Ghi chú</label><input id="k_note" placeholder="tuỳ chọn">
   <br><button class="btn pri big" onclick="mkGo(this)">${ic('key')} Tạo key & lấy tin nhắn</button></div></div>
 <div id="mkres"></div>`;
 const first=pkList[0];if(first)mkSel(first.id)}
let CURPK='';
function mkSel(id){if(!id)return;CURPK=id;document.querySelectorAll('.optpk').forEach(b=>b.classList.toggle('on',b.dataset.pid===id));
 $('mkform').classList.remove('hide');$('k_price').value=(PK[id]&&PK[id].price)||''}
async function mkGo(btn){
 if(!CURPK)return toast('Chọn gói trước');
 const name=$('k_name')?$('k_name').value.trim():'';
 if(name.length<2){$('k_name').focus();return toast('⚠️ BẮT BUỘC nhập TÊN KHÁCH HÀNG')}
 const b={package_id:CURPK,count:+$('k_n').value||1,name,note:($('k_note')?$('k_note').value:'').trim()};
 if(ME.quyen.custom_price)b.price=$('k_price').value.trim();
 btn.disabled=true;btn.classList.add('loading');let j;try{j=await post('/ctv/api/keys',b)}catch(e){btn.disabled=false;btn.classList.remove('loading');return}
 btn.disabled=false;btn.classList.remove('loading');if(!j.ok)return toast(j.thong_bao||'Lỗi');
 window._mk=(j.tin_nhan_thanh_toan||[]).map(x=>({key:x.key,msg:x.tin_nhan}));
 $('mkres').innerHTML=`<div class="card"><h2>✅ Đã tạo ${j.da_tao} key · ĐH ${esc(j.don_hang)}</h2>
  <div class="chips" style="margin:10px 0">${window._mk.map(m=>`<span class="chip mono">${esc(m.key)}</span>`).join('')}</div>
  ${window._mk.map((m,i)=>`<div class="msg" style="margin-bottom:8px">${esc(m.msg)}</div><div style="display:flex;gap:6px;margin-bottom:10px"><button class="btn pri" style="flex:1" onclick="cp(_mk[${i}].msg,'tin nhắn')">${ic('copy')} Copy tin nhắn</button><button class="btn" onclick="cp('${m.key}','key')">${ic('key')} Key</button></div>`).join('')}
  ${window._mk.length>1?`<button class="btn big" onclick="cp(_mk.map(m=>m.msg).join('\\n\\n'),'tất cả')">Copy tất cả</button>`:''}</div>`;
 toast('Đã tạo '+j.da_tao+' key');klFetch();if(j.cong_no)ME.cong_no=j.cong_no;
 $('mkres').scrollIntoView({behavior:'smooth'})}
const vnd=k=>(Number(k||0)*1000).toLocaleString('vi-VN');
function fmtCd(s){s=Math.max(0,Math.floor(s));const h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;return (h?h+'g ':'')+String(m).padStart(2,'0')+'p '+String(x).padStart(2,'0')+'s'}
const TTLBL={cho_ck:['Chờ chuyển khoản','idle'],cho_duyet:['Chờ admin duyệt','exp'],da_duyet:['Đã duyệt','act'],tu_choi:['Bị từ chối','ban']};
let PAYT=null;
async function payView(){
 clearInterval(PAYT);$('v').innerHTML='<div class="skel"></div><div class="skel"></div>';
 let j;try{j=await api('/ctv/api/pay')}catch(e){return}
 ME.cong_no=j.cong_no;const c=j.cong_no,s=j.phieu,B=j.bank||{};let h=debtCard(c,1);
 if(s){const wait=s.trang_thai==='cho_duyet',lb=TTLBL[s.trang_thai]||['',''];
  h+=`<div class="tk"><div class="hd"><div class="lg">P</div><div><small>Đơn thanh toán điện tử</small><b>${esc(s.ma)}</b></div><span class="pill ${lb[1]}">${lb[0]}</span></div>
  <div class="stp"><div class="${wait?'done':'on'}"><i>1</i>Chuyển khoản</div><div class="${wait?'done':''}"><i>2</i>Báo đã thanh toán</div><div class="${wait?'on':''}"><i>3</i>Admin duyệt</div></div>
  <div class="amt"><span>Số tiền cần thanh toán</span><b>${vnd(s.so_tien_k)} đ</b><em>${s.so_tien_k}K · ${s.don.length} đơn · tạo ${esc(String(s.tao_luc||'').slice(11,16))}</em></div>
  <div class="cut"><i></i><i></i></div>
  <div class="qr"><div class="qh"><span>${esc(B.ten||'BIDV')}</span><em>VIETQR</em></div><div id="qrbox" style="min-height:180px"></div></div>
  <p id="qrnote" class="mut" style="text-align:center;margin:8px 16px 0"></p>
  <div class="rows">
   <div class="r"><span>Ngân hàng</span><b>${esc(B.ten||'')} · ${esc(B.ten_day_du||'')}</b></div>
   <div class="r"><span>Số TK</span><b class="big">${esc(B.stk||'')}</b><button class="btn sm" onclick="cp('${esc(B.stk||'')}','STK')">${ic('copy')}</button></div>
   <div class="r"><span>Chủ TK</span><b>${esc(B.chu_tk||'')}</b></div>
   <div class="r"><span>Số tiền</span><b class="big">${s.so_tien_k*1000}</b><button class="btn sm" onclick="cp('${s.so_tien_k*1000}','số tiền')">${ic('copy')}</button></div>
   <div class="r"><span>Nội dung CK</span><b class="big">${esc(s.noi_dung)}</b><button class="btn sm" onclick="cp('${esc(s.noi_dung)}','nội dung')">${ic('copy')}</button></div>
   <div class="r"><span>Hạn chốt</span><b>${esc(c.chot)} hôm nay${c.no_k&&c.giay_con_lai>0?' · còn <span class="cd" id="cd"></span>':''}</b></div></div>
  <div class="warn ${c.thu_hoi?'bad':''}">${c.thu_hoi?'🔒 Key của bạn đang bị THU HỒI. Chuyển khoản → bấm “Đã thanh toán” → admin duyệt xong sẽ tự mở lại toàn bộ key + chức năng.':'⚠️ Quá '+esc(c.chot)+' mà còn nợ và chưa báo thanh toán → hệ thống <b>tự thu hồi TOÀN BỘ key</b> + khóa chức năng. Ghi ĐÚNG nội dung chuyển khoản để admin đối chiếu.'}</div>
  <div class="ft">${wait?`<div class="msg" style="margin-bottom:10px">⏳ Đã gửi lúc ${esc(String(s.bao_luc||'').slice(11,16))} · bill: <b>${esc(s.bill)}</b><br>Chờ admin kiểm tra tiền và duyệt. Trong lúc chờ key không bị thu hồi.</div>
    <button class="btn big" onclick="ttUndo('${s.id}')">↩ Hủy báo / sửa bill</button>`
   :`<label style="margin-top:0">🧾 Mã giao dịch / link ảnh bill — BẮT BUỘC</label><input id="tt_bill" placeholder="VD: FT26112300123456 hoặc link ảnh bill">
    <label>Ghi chú cho admin (tuỳ chọn)</label><input id="tt_note" placeholder="VD: CK lúc 21:40 từ TK Vietcombank">
    <br><button class="btn ok big" onclick="ttPaid('${s.id}',this)">✅ Tôi đã thanh toán — gửi admin duyệt</button>
    <p class="mut" style="margin-top:8px;text-align:center">Nhớ gửi thêm ảnh bill cho admin để được duyệt nhanh.</p>`}</div>
  ${s.don.length?`<div style="padding:0 16px 16px"><label style="margin-top:0">Các đơn trong phiếu</label>${s.don.map(o=>`<div class="m" style="display:flex;justify-content:space-between;padding:6px 0;border-bottom:1px solid #1c2030;font-size:12.5px"><span><b class="mono">${esc(o.id)}</b> · ${esc(o.khach||'')}</span><b>${o.con_no_k}K</b></div>`).join('')}</div>`:''}</div>`}
 else h+=`<div class="card" style="text-align:center;padding:26px"><div style="font-size:38px">✅</div><h2 style="margin-top:6px">Không còn công nợ</h2><p class="mut" style="margin-top:4px">Khi bạn tạo key mới, đơn thanh toán điện tử sẽ tự sinh tại đây.</p></div>`;
 const H=j.lich_su||[];
 if(H.length)h+=`<div class="card"><h2>📜 Lịch sử thanh toán</h2><div style="margin-top:10px">${H.map(x=>{const lb=TTLBL[x.trang_thai]||['',''];return `<div class="kr"><div class="t"><span class="k">${esc(x.ma)}</span><span class="pill ${lb[1]}">${lb[0]}</span><span style="margin-left:auto"><b>${x.trang_thai==='da_duyet'?x.thuc_nhan_k:x.so_tien_k}K</b></span></div><div class="m"><span>${esc(String(x.duyet_luc||x.tao_luc||'').slice(0,16).replace('T',' '))}</span>${x.ghi_chu_admin?`<span>💬 ${esc(x.ghi_chu_admin)}</span>`:''}</div></div>`}).join('')}</div></div>`;
 $('v').innerHTML=h;
 if(s)drawQR(s);
 if(c.no_k>0&&c.giay_con_lai>0){let left=c.giay_con_lai;const t=()=>{const e=$('cd');if(e)e.textContent=left>0?fmtCd(left):'ĐÃ QUÁ HẠN';left--};t();PAYT=setInterval(t,1000)}}
function drawQR(s,tries){const box=$('qrbox'),note=$('qrnote');if(!box)return;tries=tries||0;
 const img=document.createElement('img');img.alt='QR thanh toán';
 const fb=()=>{img.src='/pay/qr.jpg';note.textContent='QR tĩnh của ngân hàng — hãy tự nhập ĐÚNG số tiền và nội dung chuyển khoản bên dưới'};
 if(!window.qrcode&&tries<4){box.innerHTML='<div class="mut" style="text-align:center;padding:60px 0;color:#666e88">Đang tạo QR…</div>';return setTimeout(()=>drawQR(s,tries+1),500)}
 try{if(!window.qrcode||!s.payload)throw 0;const q=qrcode(0,'M');q.addData(s.payload);q.make();img.src=q.createDataURL(8,2);note.textContent='Quét bằng app ngân hàng — đã điền sẵn số tiền và nội dung chuyển khoản'}catch(e){fb()}
 box.innerHTML='';box.appendChild(img)}
async function ttPaid(id,btn){const b=($('tt_bill').value||'').trim();if(b.length<4){$('tt_bill').focus();return toast('⚠️ Nhập mã giao dịch / link ảnh bill (≥4 ký tự)')}
 if(!confirm('Xác nhận bạn ĐÃ chuyển khoản đúng số tiền + nội dung? Khai sai sẽ bị khóa tài khoản.'))return;
 btn.classList.add('loading');let j;try{j=await post('/ctv/api/pay/'+encodeURIComponent(id)+'/paid',{bill:b,note:($('tt_note').value||'').trim()})}catch(e){btn.classList.remove('loading');return}
 btn.classList.remove('loading');toast(j.thong_bao||'Xong');if(j.ok)payView()}
async function ttUndo(id){const j=await post('/ctv/api/pay/'+encodeURIComponent(id)+'/undo',{});toast(j.thong_bao||'Xong');if(j.ok)payView()}
let KST='all',KLIM=30;
async function odView(){$('v').innerHTML='<div class="skel"></div><div class="skel"></div>';let j;try{j=await api('/ctv/api/orders')}catch(e){return}
 ME.cong_no=j.cong_no;const L=j.don_hang||[];
 $('v').innerHTML=debtCard(j.cong_no)+`<div class="card"><h2>🧾 Đơn & bill thanh toán</h2><p class="mut" style="margin:4px 0 12px">MỖI đơn phải gửi bill (mã giao dịch / link ảnh) của khách. Tạo key không có bill → vi phạm, mất quyền.</p>
  ${L.length?L.map(o=>`<div class="kr"><div class="t"><span class="k">${esc(o.id)}</span><span class="pill ${o.bill_ok?'act':o.bill?'idle':'ban'}">${o.bill_ok?'bill đã duyệt':o.bill?'chờ duyệt':'CHƯA CÓ BILL'}</span></div>
   <div class="m"><span>👤 <b>${esc(o.khach||'')}</b></span><span>${esc(o.goi||'')} · ${o.so_key} key</span><span>Bán ${esc(o.gia||'')}</span><span>Nhập <b>${o.gia_nhap_k}K</b></span></div>
   ${o.bill_ok?`<div class="m"><span>Bill: ${esc(o.bill)}</span></div>`:`<div style="display:flex;gap:6px;margin-top:8px"><input id="bl_${o.id}" value="${esc(o.bill||'')}" placeholder="Mã GD / link ảnh bill"><button class="btn pri sm" onclick="sendBill('${o.id}')">Gửi</button></div>`}</div>`).join(''):'<div class="mut" style="text-align:center;padding:20px">Chưa có đơn nào</div>'}</div>`}
async function sendBill(id){const j=await post('/ctv/api/orders/'+encodeURIComponent(id)+'/bill',{bill:$('bl_'+id).value});toast(j.thong_bao||'Xong');if(j.ok)odView()}
function klRenderIn(){$('v').innerHTML=`<div class="card">
  <div style="display:flex;gap:8px;align-items:center;margin-bottom:10px"><input id="kq" placeholder="🔍 Tìm key / tên khách" oninput="KLIM=30;klRender()" style="flex:1"><button class="btn sm" onclick="klFetch()">↺</button></div>
  <div class="chips" style="margin-bottom:12px">${[['all','Tất cả'],['hoạt động','Hoạt động'],['chưa kích hoạt','Chưa kích hoạt'],['hết hạn','Hết hạn'],['khóa','Khóa']].map(([k,n])=>`<button class="chip ${KST===k?'on':''}" onclick="KST='${k}';KLIM=30;klRenderIn()">${n}</button>`).join('')}<button class="chip" onclick="cp(KEYS.filter(k=>KST==='all'||k.trang_thai===KST).map(k=>k.key).join('\\n'),'danh sách key')">📋 Copy key</button></div>
  <div id="klbox"></div></div>`;klRender()}
function klRender(){const box=$('klbox');if(!box)return;
 const q=(($('kq')&&$('kq').value)||'').toLowerCase().trim();
 const L0=KEYS.filter(k=>(KST==='all'||k.trang_thai===KST)&&(!q||[k.key,k.ten,k.don_hang,k.goi].join(' ').toLowerCase().includes(q))),L=L0.slice(0,KLIM);
 box.innerHTML=L.length?L.map(k=>`<div class="kr"><div class="t"><span class="k">${esc(k.key)}</span><span class="pill ${pillSt(k.trang_thai)}">${esc(k.trang_thai)}</span></div>
  <div class="m"><span>👤 <b>${esc(k.ten||'')}</b></span><span>${esc(k.goi||'')} · ${esc(k.gia||'')}</span><span>Tạo ${esc(String(k.ngay_tao||'').slice(0,16).replace('T',' '))}</span>${k.da_kich_hoat?`<span>KH ${esc(String(k.ngay_kich_hoat||'').slice(0,16).replace('T',' '))}</span>`:'<span>chưa kích hoạt</span>'}</div>
  <div class="a"><button class="btn sm" onclick="keyMsg('${k.key}')">📋 Tin nhắn</button>
   ${ME.quyen.lock_key?(k.trang_thai==='khóa'?`<button class="btn sm ok" onclick="keyAct('${k.key}',{status:'active'})">🔓 Mở khóa</button>`:`<button class="btn sm bad" onclick="keyAct('${k.key}',{status:'banned'})">🔒 Khóa key</button>`):''}
   ${ME.quyen.extend_key?`<button class="btn sm" onclick="keyExt('${k.key}')">⏱ *</button>`:''}</div></div>`).join('')
  :'<div class="mut" style="text-align:center;padding:24px">Chưa có key nào</div>';
 if(L0.length>L.length)box.innerHTML+=`<button class="btn big" onclick="KLIM+=30;klRender()">Xem thêm (${L0.length-L.length})</button>`}
async function keyAct(id,b){const j=await post('/ctv/api/keys/'+encodeURIComponent(id),b);if(j.ok){toast('Đã cập nhật');klFetch();if(CUR==='ov')ovView()}else toast(j.thong_bao||'Lỗi')}
function keyExt(id){const n=prompt('Cộng thêm bao nhiêu NGÀY cho '+id+'?','0');if(n===null)return;
 const h=prompt('Cộng thêm bao nhiêu GIỜ?','0');if(h===null)return;
 keyAct(id,{extend_days:n||0,extend_hours:h||0})}
async function keyMsg(id){let j;try{j=await api('/ctv/api/keys/'+encodeURIComponent(id)+'/msg')}catch(e){return}
 if(!j.ok)return toast(j.thong_bao||'Lỗi');window._km=j.tin_nhan;
 const d=document.createElement('div');d.setAttribute('data-modal','1');d.style.cssText='position:fixed;inset:0;background:rgba(0,0,0,.65);display:flex;align-items:center;justify-content:center;z-index:90;padding:16px';
 d.innerHTML='<div style="background:#0e1018;border:1px solid #232838;border-radius:16px;max-width:480px;width:100%;max-height:82vh;overflow:auto;padding:16px"><h2 style="margin-bottom:10px">'+esc(id)+'</h2><div class="msg">'+esc(j.tin_nhan)+'</div><div style="display:flex;gap:8px;margin-top:12px"><button class="btn pri" style="flex:1" id="_kcp">'+ic('copy')+' Copy tin nhắn</button><button class="btn" id="_kcl">Đóng</button></div></div>';
 document.body.appendChild(d);
 d.querySelector('#_kcp').onclick=()=>cp(window._km,'tin nhắn');
 d.querySelector('#_kcl').onclick=()=>d.remove();
 d.onclick=e=>{if(e.target===d)d.remove()}}
(async()=>{try{const r=await fetch('/ctv/api/overview',{credentials:'same-origin'});if(r.status===200)return start()}catch(e){}
 showLogin();$('login').classList.remove('hide')})();
</script></body></html>
"""

@app.route("/ctv", methods=["GET"])
def ctv_page():
    r = make_response(CTIV_HTML, 200)
    r.headers["Content-Type"] = "text/html; charset=utf-8"; r.headers["Cache-Control"] = "no-store"
    return r

app.add_url_rule("/admin/makey", endpoint="makey_alias", view_func=makey, methods=["GET", "POST"])
app.add_url_rule("/admin/api/<token>/<code>", endpoint="api_predict_alias", view_func=api_predict, methods=["GET", "OPTIONS"])
app.add_url_rule("/admin/api/<token>/history/<code>", endpoint="api_history_alias", view_func=api_history, methods=["GET"])

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, threaded=True)
