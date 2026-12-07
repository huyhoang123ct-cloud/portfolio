-- Gom mọi dòng cùng mã ngân hàng, năm và khoản mục bằng SUM như Excel.
-- Tính TOI, thu ngoài lãi, vốn chủ sở hữu ngân hàng mẹ và tổng nợ nhóm 3–5.
DROP VIEW IF EXISTS v_tong_hop;
CREATE VIEW v_tong_hop AS
WITH khoan_muc AS (
    SELECT ma, nam,
        SUM(CASE WHEN ma_khoan_muc = 'thu_nhap_lai_thuan' THEN gia_tri_trieu_dong ELSE 0 END) AS thu_nhap_lai_thuan,
        SUM(CASE WHEN ma_khoan_muc = 'tong_thu_nhap_hd' THEN gia_tri_trieu_dong ELSE 0 END) AS tong_thu_nhap_hd,
        SUM(CASE WHEN ma_khoan_muc = 'chi_phi_hd' THEN gia_tri_trieu_dong ELSE 0 END) AS chi_phi_hd,
        SUM(CASE WHEN ma_khoan_muc = 'ln_truoc_du_phong' THEN gia_tri_trieu_dong ELSE 0 END) AS ln_truoc_du_phong,
        SUM(CASE WHEN ma_khoan_muc = 'chi_phi_du_phong' THEN gia_tri_trieu_dong ELSE 0 END) AS chi_phi_du_phong,
        SUM(CASE WHEN ma_khoan_muc = 'lntt' THEN gia_tri_trieu_dong ELSE 0 END) AS lntt,
        SUM(CASE WHEN ma_khoan_muc = 'lnst' THEN gia_tri_trieu_dong ELSE 0 END) AS lnst,
        SUM(CASE WHEN ma_khoan_muc = 'lnst_me' THEN gia_tri_trieu_dong ELSE 0 END) AS lnst_me,
        SUM(CASE WHEN ma_khoan_muc = 'tong_tai_san' THEN gia_tri_trieu_dong ELSE 0 END) AS tong_tai_san,
        SUM(CASE WHEN ma_khoan_muc = 'von_csh' THEN gia_tri_trieu_dong ELSE 0 END) AS von_csh,
        SUM(CASE WHEN ma_khoan_muc = 'loi_ich_cdks' THEN gia_tri_trieu_dong ELSE 0 END) AS loi_ich_cdks,
        SUM(CASE WHEN ma_khoan_muc = 'cho_vay_gop' THEN gia_tri_trieu_dong ELSE 0 END) AS cho_vay_gop,
        SUM(CASE WHEN ma_khoan_muc = 'du_phong_cho_vay' THEN gia_tri_trieu_dong ELSE 0 END) AS du_phong_cho_vay,
        SUM(CASE WHEN ma_khoan_muc = 'tien_gui_kh' THEN gia_tri_trieu_dong ELSE 0 END) AS tien_gui_kh,
        SUM(CASE WHEN ma_khoan_muc = 'casa_tp' THEN gia_tri_trieu_dong ELSE 0 END) AS casa_tp,
        SUM(CASE WHEN ma_khoan_muc = 'tiet_kiem_kkh' THEN gia_tri_trieu_dong ELSE 0 END) AS tiet_kiem_kkh,
        SUM(CASE WHEN ma_khoan_muc = 'no_nhom3' THEN gia_tri_trieu_dong ELSE 0 END) AS no_nhom3,
        SUM(CASE WHEN ma_khoan_muc = 'no_nhom4' THEN gia_tri_trieu_dong ELSE 0 END) AS no_nhom4,
        SUM(CASE WHEN ma_khoan_muc = 'no_nhom5' THEN gia_tri_trieu_dong ELSE 0 END) AS no_nhom5
    FROM so_lieu_goc
    GROUP BY ma, nam
)
SELECT khoan_muc.*,
    ln_truoc_du_phong + chi_phi_hd AS toi,
    ln_truoc_du_phong + chi_phi_hd - thu_nhap_lai_thuan AS ngoai_lai,
    von_csh - loi_ich_cdks AS von_csh_me,
    no_nhom3 + no_nhom4 + no_nhom5 AS no_xau
FROM khoan_muc;

-- Nối cùng ngân hàng với năm liền trước và lấy trung bình hai số cuối kỳ.
-- Dùng số cuối năm 2020 làm đầu kỳ 2021.
DROP VIEW IF EXISTS v_binh_quan;
CREATE VIEW v_binh_quan AS
SELECT nay.*,
    (truoc.tong_tai_san + nay.tong_tai_san) / 2.0 AS tong_tai_san_bq,
    (truoc.von_csh_me + nay.von_csh_me) / 2.0 AS von_csh_me_bq,
    (truoc.cho_vay_gop + nay.cho_vay_gop) / 2.0 AS cho_vay_gop_bq,
    truoc.cho_vay_gop AS cho_vay_gop_dau_ky,
    truoc.tien_gui_kh AS tien_gui_kh_dau_ky
FROM v_tong_hop AS nay
JOIN v_tong_hop AS truoc ON truoc.ma = nay.ma AND truoc.nam = nay.nam - 1
WHERE nay.nam BETWEEN 2021 AND 2025;

-- NIM và ROA dùng tổng tài sản bình quân. ROE dùng vốn ngân hàng mẹ bình quân.
-- Nợ xấu và bao phủ dùng số cuối kỳ. Chi phí tín dụng dùng cho vay gộp bình quân.
-- Tăng trưởng bằng cuối năm chia đầu năm rồi trừ 1. Các tỉ lệ ở dạng thập phân.
DROP VIEW IF EXISTS v_chi_so;
CREATE VIEW v_chi_so AS
SELECT ma, nam,
    thu_nhap_lai_thuan / tong_tai_san_bq AS nim,
    chi_phi_hd / toi AS cir,
    lnst / tong_tai_san_bq AS roa,
    lnst_me / von_csh_me_bq AS roe,
    no_xau / cho_vay_gop AS ty_le_no_xau,
    du_phong_cho_vay / no_xau AS bao_phu_no_xau,
    chi_phi_du_phong / cho_vay_gop_bq AS chi_phi_tin_dung,
    cho_vay_gop / cho_vay_gop_dau_ky - 1 AS tang_truong_cho_vay,
    tien_gui_kh / tien_gui_kh_dau_ky - 1 AS tang_truong_tien_gui
FROM v_binh_quan;

-- Chia các khoản thu, chi và thuế cho tổng tài sản bình quân. Chi phí mang dấu âm.
-- Cộng bốn phần ra LNTT trên tài sản, cộng thuế ra ROA và đối chiếu với LNST trên tài sản.
DROP VIEW IF EXISTS v_tach_roa;
CREATE VIEW v_tach_roa AS
WITH thanh_phan AS (
    SELECT ma, nam,
        thu_nhap_lai_thuan / tong_tai_san_bq AS lai_thuan_tren_ts,
        ngoai_lai / tong_tai_san_bq AS ngoai_lai_tren_ts,
        -chi_phi_hd / tong_tai_san_bq AS chi_phi_hd_tren_ts,
        -chi_phi_du_phong / tong_tai_san_bq AS chi_phi_du_phong_tren_ts,
        -(lntt - lnst) / tong_tai_san_bq AS thue_tren_ts,
        lnst / tong_tai_san_bq AS roa,
        tong_tai_san_bq / von_csh_me_bq AS don_bay
    FROM v_binh_quan
), truoc_thue AS (
    SELECT thanh_phan.*,
        lai_thuan_tren_ts + ngoai_lai_tren_ts + chi_phi_hd_tren_ts
            + chi_phi_du_phong_tren_ts AS lntt_tren_ts
    FROM thanh_phan
)
SELECT ma, nam, lai_thuan_tren_ts, ngoai_lai_tren_ts, chi_phi_hd_tren_ts,
    chi_phi_du_phong_tren_ts, lntt_tren_ts, thue_tren_ts,
    lntt_tren_ts + thue_tren_ts AS roa_tach,
    roa, don_bay,
    lntt_tren_ts + thue_tren_ts - roa AS kiem_tra
FROM truoc_thue;

-- Lấy trung bình đơn giản các tỉ lệ từng năm 2021–2025 theo ngân hàng.
DROP VIEW IF EXISTS v_binh_quan_5_nam;
CREATE VIEW v_binh_quan_5_nam AS
SELECT c.ma,
    AVG(c.nim) AS nim,
    AVG(c.cir) AS cir,
    AVG(c.roa) AS roa,
    AVG(c.roe) AS roe,
    AVG(c.ty_le_no_xau) AS ty_le_no_xau,
    AVG(c.bao_phu_no_xau) AS bao_phu_no_xau,
    AVG(c.chi_phi_tin_dung) AS chi_phi_tin_dung,
    AVG(c.tang_truong_cho_vay) AS tang_truong_cho_vay,
    AVG(c.tang_truong_tien_gui) AS tang_truong_tien_gui,
    AVG(t.lai_thuan_tren_ts) AS lai_thuan_tren_ts,
    AVG(t.ngoai_lai_tren_ts) AS ngoai_lai_tren_ts,
    AVG(t.chi_phi_hd_tren_ts) AS chi_phi_hd_tren_ts,
    AVG(t.chi_phi_du_phong_tren_ts) AS chi_phi_du_phong_tren_ts,
    AVG(t.lntt_tren_ts) AS lntt_tren_ts,
    AVG(t.thue_tren_ts) AS thue_tren_ts,
    AVG(t.roa_tach) AS roa_tach,
    AVG(t.don_bay) AS don_bay,
    AVG(t.kiem_tra) AS kiem_tra
FROM v_chi_so AS c
JOIN v_tach_roa AS t USING (ma, nam)
GROUP BY c.ma;

-- Mẫu 1: Chỉ số năm 2025 theo thứ tự ngân hàng.
SELECT n.ten, c.*
FROM v_chi_so AS c
JOIN ngan_hang AS n USING (ma)
WHERE c.nam = 2025
ORDER BY n.thu_tu;

-- Mẫu 2: ROE, ROA và đòn bẩy bình quân 2021–2025 theo ngân hàng.
SELECT n.ten, b.ma, b.roe, b.roa, b.don_bay
FROM v_binh_quan_5_nam AS b
JOIN ngan_hang AS n USING (ma)
ORDER BY n.thu_tu;

-- Mẫu 3: Các thành phần ROA của MB qua từng năm.
SELECT * FROM v_tach_roa WHERE ma = 'MBB' ORDER BY nam;
