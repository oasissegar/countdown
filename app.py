import streamlit as st
from datetime import date

# Konfigurasi halaman
st.set_page_config(page_title="Hitung Hari & Persentase", layout="centered")

# Judul
st.title("Perjalanan Waktu: 10 Agustus 2025 → 28 Desember 2026")

# Tanggal tetap
START_DATE = date(2025, 8, 10)
END_DATE = date(2026, 12, 28)
TODAY = date.today()  # ← Real-time: otomatis update setiap hari

# Validasi: pastikan TODAY tidak di luar rentang
if TODAY < START_DATE:
    st.warning(f"Tanggal hari ini ({TODAY}) masih sebelum periode dimulai!")
    days_passed = 0
    percentage = 0.0
elif TODAY > END_DATE:
    st.success("Periode sudah selesai!")
    days_passed = (END_DATE - START_DATE).days
    percentage = 100.0
else:
    days_passed = (TODAY - START_DATE).days
    percentage = (days_passed / (END_DATE - START_DATE).days) * 100

# Total hari
total_days = (END_DATE - START_DATE).days

# Tampilan utama
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Hari", f"{total_days:,}")
    
with col2:
    st.metric("Hari Berjalan", f"{days_passed:,}")
    
with col3:
    st.metric("Persentase", f"{percentage:.2f}%")

# Progress bar
st.progress(min(percentage / 100, 1.0))  # Maksimal 100%

# Rincian tanggal
st.markdown("---")
st.markdown("### Rincian Tanggal")
st.write(f"**Mulai**: {START_DATE.strftime('%d %B %Y')}")
st.write(f"**Sekarang**: {TODAY.strftime('%d %B %Y')} (Real-time)")
st.write(f"**Selesai**: {END_DATE.strftime('%d %B %Y')}")

# Sisa hari
if TODAY <= END_DATE:
    remaining_days = (END_DATE - TODAY).days
    st.info(f"**Sisa hari**: {remaining_days:,} hari lagi")

# Footer
st.caption("Aplikasi ini otomatis update setiap hari menggunakan `date.today()`")
