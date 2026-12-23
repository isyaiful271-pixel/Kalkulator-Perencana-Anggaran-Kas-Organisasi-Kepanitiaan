import streamlit as st
import os

# Set working directory (uncomment if needed)
# os.chdir("C:\\Users\\-\\OneDrive\\Documents\\DDP TA")
st.set_page_config(
    page_title="Anggaran Kas",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------- CSS ----------------
st.markdown(
    """
    <style>
        .block-container {
            max-width: 1480px;
            padding-top: 1.5rem;
            padding-bottom: 2rem;
        }
        .phone-card {
            border: 1.5px solid #cfd3d8;
            border-radius: 14px;
            background: #ffffff;
            overflow: hidden;
            box-shadow: 0 2px 8px rgba(0,0,0,0.03);
        }
        .phone-header {
            background: #eceae6;
            padding: 10px 16px;
            font-size: 13px;
            font-weight: 600;
            color: #3a3d42;
            border-bottom: 1px solid #dcd9d4;
        }
        .phone-body {
            padding: 16px;
        }
        .item-box {
            border: 1px solid #d7d9dd;
            border-radius: 6px;
            padding: 10px 12px;
            margin-bottom: 8px;
            background: #fff;
        }
        .alert-box {
            border: 1px solid #9d5b5b;
            background: #f5e6e6;
            color: #6b2b2b;
            border-radius: 6px;
            padding: 10px 12px;
            font-size: 13px;
            margin-bottom: 14px;
        }
        .div-card-aman {
            border: 1px solid #d7d9dd;
            border-radius: 6px;
            padding: 10px 12px;
            margin-bottom: 10px;
            background: #fff;
        }
        .div-card-over {
            border: 1px solid #9d5b5b;
            border-radius: 6px;
            padding: 10px 12px;
            margin-bottom: 10px;
            background: #f5e6e6;
        }
        .badge-aman {
            float: right;
            font-size: 11px;
            padding: 1px 7px;
            border: 1px solid #b5b8be;
            border-radius: 3px;
            color: #333;
            background: #fafafa;
        }
        .badge-over {
            float: right;
            font-size: 11px;
            padding: 1px 7px;
            border: 1px solid #9d5b5b;
            border-radius: 3px;
            color: #6b2b2b;
            background: #fff;
        }
        .prog-wrap {
            width: 100%;
            height: 10px;
            background: #c8c8c8;
            border-radius: 2px;
            overflow: hidden;
            margin-bottom: 14px;
        }
        .prog-fill-normal {
            height: 100%;
            background: #8c8c8c;
        }
        .prog-fill-over {
            width: 100%;
            height: 100%;
            background: #6b2b2b;
        }
        .muted {
            color: #666;
            font-size: 12px;
        }
        .ringkasan-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
            margin-top: 6px;
            margin-bottom: 10px;
        }
        .ringkasan-table td {
            border: 1px solid #cfd3d8;
            padding: 7px 10px;
        }
        .ringkasan-table td:last-child {
            text-align: right;
            font-weight: 600;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def fmt_rp(value: float) -> str:
    return "Rp " + f"{round(value):,}".replace(",", ".")


def fmt_num(value: float) -> str:
    return f"{round(value):,}".replace(",", ".")


# ---------------- SESSION STATE (Data Awal Sesuai Wireframe) ----------------
if "active_tab" not in st.session_state:
    st.session_state.active_tab = "Kalkulator"

if "items" not in st.session_state:
    st.session_state["items"] = [
        {"barang": "Nasi box", "divisi": "Konsumsi", "qty": 100, "harga": 25000},
        {"barang": "Air mineral", "divisi": "Konsumsi", "qty": 10, "harga": 40000},
        {"barang": "Honor MC", "divisi": "Acara", "qty": 1, "harga": 500000},
        {"barang": "Banner", "divisi": "Perlengkapan", "qty": 2, "harga": 150000},
    ]

if "pakai_ppn" not in st.session_state:
    st.session_state.pakai_ppn = True

if "pakai_tak_terduga" not in st.session_state:
    st.session_state.pakai_tak_terduga = True

if "transaksi" not in st.session_state:
    st.session_state.transaksi = [
        {"tanggal": "01/12", "keterangan": "Iuran peserta", "jenis": "Masuk", "divisi": "", "nominal": 5000000},
        {"tanggal": "03/12", "keterangan": "Nasi box", "jenis": "Keluar", "divisi": "Konsumsi", "nominal": 2500000},
        {"tanggal": "05/12", "keterangan": "Honor MC", "jenis": "Keluar", "divisi": "Acara", "nominal": 400000},
        {"tanggal": "06/12", "keterangan": "Cetak banner", "jenis": "Keluar", "divisi": "Perlengkapan", "nominal": 400000},
    ]

if "pagu_divisi" not in st.session_state:
    st.session_state.pagu_divisi = {
        "Konsumsi": 4000000,
        "Acara": 650000,
        "Perlengkapan": 400000,
    }


# ---------------- PERHITUNGAN RAB (Sesuai Flowchart & Wireframe) ----------------
def hitung_rab():
    subtotal_per_divisi = {}
    for it in st.session_state.get("items", []):
        sub = it["qty"] * it["harga"]
        subtotal_per_divisi[it["divisi"]] = subtotal_per_divisi.get(it["divisi"], 0) + sub

    subtotal = sum(subtotal_per_divisi.values())
    ppn = subtotal * 0.11 if st.session_state.pakai_ppn else 0.0
    tak_terduga = (subtotal + ppn) * 0.10 if st.session_state.pakai_tak_terduga else 0.0
    total_rab = subtotal + ppn + tak_terduga

    # Faktor proporsi per divisi agar total per divisi konsisten dengan PPN & dana tak terduga
    faktor = (total_rab / subtotal) if subtotal > 0 else 1.0
    rab_per_divisi = {div: sub * faktor for div, sub in subtotal_per_divisi.items()}

    return {
        "subtotal": subtotal,
        "ppn": ppn,
        "tak_terduga": tak_terduga,
        "total_rab": total_rab,
        "subtotal_per_divisi": subtotal_per_divisi,
        "rab_per_divisi": rab_per_divisi,
    }


def hitung_kas():
    kas_masuk = sum(t["nominal"] for t in st.session_state.transaksi if t["jenis"] == "Masuk")
    kas_keluar = sum(t["nominal"] for t in st.session_state.transaksi if t["jenis"] == "Keluar")
    sisa_saldo = kas_masuk - kas_keluar

    keluar_per_divisi = {}
    for t in st.session_state.transaksi:
        if t["jenis"] == "Keluar" and t["divisi"]:
            keluar_per_divisi[t["divisi"]] = keluar_per_divisi.get(t["divisi"], 0) + t["nominal"]

    return kas_masuk, kas_keluar, sisa_saldo, keluar_per_divisi


rab = hitung_rab()
kas_masuk, kas_keluar, sisa_saldo, keluar_per_divisi = hitung_kas()

# ---------------- HEADER JUDUL ----------------
st.markdown("### Aplikasi anggaran kas")

# ---------------- 4 KOLOM LAYAR (PERSIS WIREFRAME) ----------------
col1, col2, col3, col4 = st.columns(4, gap="medium")

# ===== LAYAR 1: KALKULATOR RAB =====
with col1:
    st.caption("Layar 1 - Kalkulator RAB")
    st.markdown('<div class="phone-card"><div class="phone-header">Anggaran kas</div><div class="phone-body">', unsafe_allow_html=True)
    st.markdown("#### Kalkulator RAB")

    with st.form("form_rab", clear_on_submit=True):
        barang = st.text_input("Nama barang", value="", placeholder="Banner")
        divisi_options = ["Konsumsi", "Acara", "Perlengkapan", "Lainnya"]
        divisi = st.selectbox("Divisi", divisi_options, index=2)
        c_qty, c_hrg = st.columns(2)
        with c_qty:
            qty = st.number_input("Qty", min_value=0, step=1, value=2)
        with c_hrg:
            harga = st.number_input("Harga satuan (Rp)", min_value=0, step=5000, value=150000)

        c_p1, c_p2 = st.columns(2)
        with c_p1:
            ppn_chk = st.checkbox("PPN 11%", value=st.session_state.pakai_ppn)
        with c_p2:
            tt_chk = st.checkbox("Dana tak terduga 10%", value=st.session_state.pakai_tak_terduga)

        submitted = st.form_submit_button("Tambah item", use_container_width=True)
        if submitted:
            if not barang.strip() or qty <= 0 or harga <= 0:
                st.error("Input tidak valid: isi nama barang, qty > 0, dan harga > 0.")
            else:
                st.session_state.pakai_ppn = ppn_chk
                st.session_state.pakai_tak_terduga = tt_chk
                st.session_state["items"].append(
                    {"barang": barang.strip(), "divisi": divisi, "qty": int(qty), "harga": int(harga)}
                )
                st.rerun()

    st.markdown("**Daftar item**")
    for it in st.session_state["items"]:
        sub = it["qty"] * it["harga"]
        st.markdown(
            f"""
            <div class="item-box">
                <div style="display:flex; justify-content:space-between; font-weight:600;">
                    <span>{it["barang"]}</span>
                    <span>{fmt_num(sub)}</span>
                </div>
                <div class="muted">{it["divisi"]} · {it["qty"]} × {fmt_num(it["harga"])}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("**Ringkasan**")
    st.markdown(
        f"""
        <table class="ringkasan-table">
            <tr><td>Subtotal</td><td>{fmt_rp(rab["subtotal"])}</td></tr>
            <tr><td>PPN 11%</td><td>{fmt_rp(rab["ppn"])}</td></tr>
            <tr><td>Dana tak terduga 10%</td><td>{fmt_rp(rab["tak_terduga"])}</td></tr>
            <tr style="background:#f3f4f6;"><td><b>Total RAB</b></td><td>{fmt_rp(rab["total_rab"])}</td></tr>
        </table>
        <div class="muted" style="margin-bottom:10px;">Dana tak terduga dihitung dari subtotal + PPN.</div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("**Total per divisi**")
    rows_div = "".join(
        f"<tr><td>{div}</td><td>{fmt_rp(val)}</td></tr>"
        for div, val in rab["rab_per_divisi"].items()
    )
    st.markdown(
        f"""
        <table class="ringkasan-table">
            {rows_div}
        </table>
        <div class="muted">Sudah termasuk PPN dan dana tak terduga.</div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("</div></div>", unsafe_allow_html=True)

# ===== LAYAR 2: BUKU KAS =====
with col2:
    st.caption("Layar 2 - Buku kas")
    st.markdown('<div class="phone-card"><div class="phone-header">Anggaran kas</div><div class="phone-body">', unsafe_allow_html=True)
    st.markdown("#### Buku kas")

    st.markdown(
        f"""
        <div class="item-box">
            <div class="muted">Sisa saldo</div>
            <div style="font-size:18px; font-weight:700;">{fmt_rp(sisa_saldo)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    mk1, mk2 = st.columns(2)
    with mk1:
        st.markdown(
            f"""
            <div class="item-box">
                <div class="muted">Kas masuk</div>
                <div style="font-weight:700;">{fmt_rp(kas_masuk)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with mk2:
        st.markdown(
            f"""
            <div class="item-box">
                <div class="muted">Kas keluar</div>
                <div style="font-weight:700;">{fmt_rp(kas_keluar)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with st.form("form_kas", clear_on_submit=True):
        t1, t2 = st.columns(2)
        with t1:
            tanggal = st.text_input("Tanggal", value="06/12")
        with t2:
            jenis = st.selectbox("Jenis", ["Keluar", "Masuk"])
        keterangan = st.text_input("Keterangan", placeholder="Cetak banner")
        divisi_kas = st.selectbox("Divisi (jika keluar)", ["Perlengkapan", "Konsumsi", "Acara", "Lainnya", "-"])
        nominal = st.number_input("Nominal (Rp)", min_value=0, step=10000, value=0)

        simpan_kas = st.form_submit_button("Simpan transaksi", use_container_width=True)
        if simpan_kas:
            if not tanggal.strip() or not keterangan.strip() or nominal <= 0:
                st.error("Data tidak valid: lengkapi tanggal, keterangan, dan nominal > 0.")
            else:
                st.session_state.transaksi.append(
                    {
                        "tanggal": tanggal.strip(),
                        "keterangan": keterangan.strip(),
                        "jenis": jenis,
                        "divisi": divisi_kas if jenis == "Keluar" else "",
                        "nominal": int(nominal),
                    }
                )
                st.rerun()

    st.markdown("**Riwayat transaksi**")
    for tx in reversed(st.session_state.transaksi):
        tanda = "+" if tx["jenis"] == "Masuk" else "-"
        sub_info = tx["tanggal"] if tx["jenis"] == "Masuk" else f"{tx['tanggal']} · {tx['divisi']}"
        st.markdown(
            f"""
            <div class="item-box">
                <div style="display:flex; justify-content:space-between; font-weight:600;">
                    <span>{tx["keterangan"]}</span>
                    <span>{tanda}{fmt_num(tx["nominal"])}</span>
                </div>
                <div class="muted">{sub_info}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("</div></div>", unsafe_allow_html=True)

# ===== LAYAR 3: ANGGARAN PER DIVISI =====
with col3:
    st.caption("Layar 3 - Anggaran per divisi")
    st.markdown('<div class="phone-card"><div class="phone-header">Anggaran kas</div><div class="phone-body">', unsafe_allow_html=True)
    st.markdown("#### Anggaran per divisi")

    with st.form("form_pagu"):
        nama_div = st.text_input("Nama divisi", value="Konsumsi")
        pagu_val = st.number_input("Pagu (Rp)", min_value=0, step=100000, value=4000000)
        if st.form_submit_button("Simpan pagu", use_container_width=True):
            if nama_div.strip() and pagu_val > 0:
                st.session_state.pagu_divisi[nama_div.strip()] = int(pagu_val)
                st.rerun()
            else:
                st.error("Nama divisi dan pagu harus valid.")

    st.markdown("**Status anggaran**")
    semua_divisi = list(dict.fromkeys(list(st.session_state.pagu_divisi.keys()) + list(rab["rab_per_divisi"].keys())))
    for div in semua_divisi:
        pagu = st.session_state.pagu_divisi.get(div, 0)
        rab_div = rab["rab_per_divisi"].get(div, 0)
        sisa = pagu - rab_div
        is_over = sisa < 0
        card_cls = "div-card-over" if is_over else "div-card-aman"
        badge_cls = "badge-over" if is_over else "badge-aman"
        badge_txt = "Melebihi anggaran" if is_over else "Aman"

        st.markdown(
            f"""
            <div class="{card_cls}">
                <div style="margin-bottom:6px;">
                    <b>{div}</b>
                    <span class="{badge_cls}">{badge_txt}</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:13px;"><span>Pagu</span><span>{fmt_num(pagu)}</span></div>
                <div style="display:flex; justify-content:space-between; font-size:13px;"><span>RAB</span><span>{fmt_num(rab_div)}</span></div>
                <div style="display:flex; justify-content:space-between; font-size:13px;"><span>Sisa</span><span>{("-" if sisa < 0 else "") + fmt_num(abs(sisa))}</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="muted">RAB sudah termasuk PPN dan dana tak terduga.</div>', unsafe_allow_html=True)
    st.markdown("</div></div>", unsafe_allow_html=True)

# ===== LAYAR 4: MONITORING REALISASI =====
with col4:
    st.caption("Layar 4 - Monitoring realisasi")
    st.markdown('<div class="phone-card"><div class="phone-header">Anggaran kas</div><div class="phone-body">', unsafe_allow_html=True)
    st.markdown("#### Monitoring realisasi")

    peringatan_list = []
    for div in semua_divisi:
        rab_div = rab["rab_per_divisi"].get(div, 0)
        real_div = keluar_per_divisi.get(div, 0)
        if rab_div > 0 and real_div > rab_div:
            peringatan_list.append(
                f"Peringatan: {div} melebihi RAB. Realisasi {fmt_rp(real_div)} dari RAB {fmt_rp(rab_div)}."
            )

    if peringatan_list:
        st.markdown(
            f'<div class="alert-box">{"<br>".join(peringatan_list)}</div>',
            unsafe_allow_html=True,
        )

    for div in semua_divisi:
        rab_div = rab["rab_per_divisi"].get(div, 0)
        real_div = keluar_per_divisi.get(div, 0)
        pct = (real_div / rab_div * 100) if rab_div > 0 else 0.0
        is_over = real_div > rab_div and rab_div > 0
        pct_str = f"{pct:.1f}%".replace(".", ",")
        bar_cls = "prog-fill-over" if is_over else "prog-fill-normal"
        color_pct = "#6b2b2b" if is_over else "#333"
        width_val = min(pct, 100.0)

        st.markdown(
            f"""
            <div style="display:flex; justify-content:space-between; font-size:13px; margin-bottom:4px;">
                <span>{div}</span>
                <span style="color:{color_pct}; font-weight:{'700' if is_over else '500'};">{pct_str}</span>
            </div>
            <div class="prog-wrap">
                <div class="{bar_cls}" style="width:{width_val:.1f}%;"></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("</div></div>", unsafe_allow_html=True)
