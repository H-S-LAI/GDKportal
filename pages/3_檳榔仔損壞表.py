import streamlit as st
from openpyxl import load_workbook
from datetime import datetime, timedelta
import io

# ════════════════════════════════════════════════════════════════
# 檳榔仔損壞表：把後台匯出的「檳榔百貨統計.xls」的使用量 / 損毀量
# 貼到累計檔「檳榔仔損壞.xlsx」的新一天分頁。
# 做法：複製累計檔裡最新一天的分頁當範本（版面、顏色、合計公式都保留），
#       找到每個「店名 | 品名 | 使用量 | 損毀量」格子，填入當天數字。
# ════════════════════════════════════════════════════════════════


def read_daily_xls(file_bytes):
    """讀後台匯出的檳榔百貨統計 .xls → {(店號, 品名): (使用量, 損毀量)}"""
    import xlrd
    # 這種舊格式 .xls 沒寫編碼，必須指定 cp950（繁中），否則中文是亂碼
    wb = xlrd.open_workbook(file_contents=file_bytes, encoding_override='cp950')
    ws = wb.sheet_by_index(0)
    hdr = [str(ws.cell_value(0, c)).strip() for c in range(ws.ncols)]
    need = ['店號', '品名', '使用量', '損毀量']
    miss = [h for h in need if h not in hdr]
    if miss:
        return None, f"⚠️ 檔案缺少欄位：{'、'.join(miss)}（找到的欄位：{'、'.join(hdr)}）"
    ci = {h: hdr.index(h) for h in need}

    def num(v):
        try:
            return int(round(float(v)))
        except (TypeError, ValueError):
            return 0

    data = {}
    for r in range(1, ws.nrows):
        store = str(ws.cell_value(r, ci['店號'])).strip()
        item = str(ws.cell_value(r, ci['品名'])).strip()
        if not store or not item:
            continue
        data[(store, item)] = (num(ws.cell_value(r, ci['使用量'])),
                               num(ws.cell_value(r, ci['損毀量'])))
    if not data:
        return None, "⚠️ 檔案裡沒有資料"
    return data, None


def sheet_date(name, ref):
    """把 M-D 分頁名轉成日期；落在 ref 之後視為去年（處理跨年）。不是日期就回傳 None"""
    parts = str(name).strip().split('-')
    if len(parts) != 2 or not all(p.isdigit() for p in parts):
        return None
    try:
        d = datetime(ref.year, int(parts[0]), int(parts[1]))
    except ValueError:
        return None
    if d > ref:
        try:
            d = d.replace(year=d.year - 1)
        except ValueError:
            return None
    return d


def pick_template(sheetnames, target):
    """報表日之前、日期最接近的那張分頁"""
    best, best_d = None, None
    for n in sheetnames:
        d = sheet_date(n, target)
        if d is None or d >= target:
            continue
        if best_d is None or d > best_d:
            best, best_d = n, d
    return best


def fill_sheet(ws, data, target):
    """在分頁中找「店名 | 品名 | 使用量 | 損毀量」的格子並填入；回傳 (填入格數, 沒找到位置的資料)"""
    stores = {s for s, _ in data}
    items = {i for _, i in data}
    used = set()
    filled = 0
    for row in ws.iter_rows():
        for cell in row:
            v = cell.value
            if not isinstance(v, str) or v.strip() not in stores:
                continue
            store = v.strip()
            item_cell = ws.cell(cell.row, cell.column + 1)
            item = item_cell.value.strip() if isinstance(item_cell.value, str) else None
            if item not in items:
                continue  # 不是資料列（例如右下角早/中/晚表）
            use_c = ws.cell(cell.row, cell.column + 2)
            dmg_c = ws.cell(cell.row, cell.column + 3)
            # 合計等公式格不覆蓋
            if isinstance(use_c.value, str) and use_c.value.startswith('='):
                continue
            u, d = data.get((store, item), (0, 0))
            use_c.value = u
            dmg_c.value = d
            used.add((store, item))
            filled += 1
    # 標題日期（例如 115.11.28檳榔仔損毀）
    a1 = ws['A1'].value
    if isinstance(a1, str) and '檳榔仔損毀' in a1:
        ws['A1'].value = f"{target.year - 1911}.{target.month}.{target.day}檳榔仔損毀"
    missing = sorted(k for k in data if k not in used and any(data[k]))
    return filled, missing


# ════════════════════════════════════════════════════════════════
# Streamlit UI
# ════════════════════════════════════════════════════════════════

st.set_page_config(page_title="檳榔仔損壞表", layout="wide")
st.title("🧾 檳榔仔損壞表")
st.caption("上傳當天的「檳榔百貨統計.xls」和現有的「檳榔仔損壞.xlsx」，自動新增一天的分頁，不用再手動剪貼。")

c1, c2 = st.columns(2)
with c1:
    f_day = st.file_uploader("① 上傳後台匯出的「檳榔百貨統計」(.xls)", type=['xls'])
with c2:
    f_cum = st.file_uploader("② 上傳現有累計檔「檳榔仔損壞」(.xlsx)", type=['xlsx'])

default_d = (datetime.now() - timedelta(days=1)).date()
rd = st.date_input("📅 報表日期（預設昨天，可修改）", value=default_d)
target = datetime(rd.year, rd.month, rd.day)

data, err = None, None
if f_day:
    try:
        data, err = read_daily_xls(f_day.getvalue())
    except Exception as e:
        err = f"⚠️ 讀取 .xls 失敗：{e}"
    if err:
        st.error(err)
    else:
        n_store = len({s for s, _ in data})
        st.caption(f"✅ 讀入 {n_store} 家店、{len(data)} 筆品項")

wb = tpl = None
if f_cum:
    try:
        wb = load_workbook(io.BytesIO(f_cum.getvalue()))
        tpl = pick_template(wb.sheetnames, target)
        if tpl:
            st.caption(f"✅ 以「{tpl}」分頁當範本")
        else:
            st.error("⚠️ 累計檔裡找不到報表日之前的日期分頁（名稱要像 11-27）")
    except Exception as e:
        st.error(f"⚠️ 讀取累計檔失敗：{e}")

sn = f"{target.month}-{target.day}"
if wb is not None and sn in wb.sheetnames:
    st.warning(f"累計檔裡已經有「{sn}」分頁，產生時會用新的資料取代它。")

st.markdown("---")
if st.button("🚀 產生損壞表", type="primary", disabled=not (data and wb is not None and tpl)):
    if sn in wb.sheetnames:
        del wb[sn]
    src = wb[tpl]
    ws = wb.copy_worksheet(src)
    ws.title = sn
    # 複製工作表不會帶欄寬以外的列印 / 凍結設定，補上常用的
    ws.freeze_panes = src.freeze_panes
    ws.sheet_view.zoomScale = src.sheet_view.zoomScale
    # 放在範本分頁的後面（維持日期順序）
    wb.move_sheet(ws, offset=wb.sheetnames.index(tpl) + 1 - wb.sheetnames.index(sn))

    filled, missing = fill_sheet(ws, data, target)

    out = io.BytesIO()
    wb.save(out)
    st.success(f"✅ 分頁「{sn}」完成，共填入 {filled} 格。台中 / 彰化 / 日日紅合計是公式，打開 Excel 會自動計算。")
    if missing:
        st.warning("以下品項有數字，但損壞表上沒有對應的位置，沒有填入（若是新店或新品項，請先在 Excel 上加好格子）：\n\n"
                   + "、".join(f"{s} {i}（使用 {data[(s, i)][0]} / 損毀 {data[(s, i)][1]}）" for s, i in missing))
    tw = target.year - 1911
    st.download_button(
        "💾 下載 Excel",
        data=out.getvalue(),
        file_name=f"檳榔仔損壞_{tw}年{target.month}月{target.day}日.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
