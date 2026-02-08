import sxtwl
from datetime import datetime


class LunarCalendar:
    time = 21
    GAN = "Giáp Ất Bính Đinh Mậu Kỷ Canh Tân Nhâm Quý".split()
    ZHI = "Tý Sửu Dần Mão Thìn Tỵ Ngọ Mùi Thân Dậu Tuất Hợi".split()
    SHX = (
        "Tý Sửu Dần Mão Thìn Tỵ Ngọ Mùi Thân Dậu Tuất Hợi".split()
    )  # có thể map sang con giáp VN
    JIEQI = [
        "Đông Chí",
        "Tiểu Hàn",
        "Đại Hàn",
        "Lập Xuân",
        "Vũ Thủy",
        "Kinh Trập",
        "Xuân Phân",
        "Thanh Minh",
        "Cốc Vũ",
        "Lập Hạ",
        "Tiểu Mãn",
        "Mang Chủng",
        "Hạ Chí",
        "Tiểu Thử",
        "Đại Thử",
        "Lập Thu",
        "Xử Thử",
        "Bạch Lộ",
        "Thu Phân",
        "Hàn Lộ",
        "Sương Giáng",
        "Lập Đông",
        "Tiểu Tuyết",
        "Đại Tuyết",
    ]
    WEEK = ["CN", "T2", "T3", "T4", "T5", "T6", "T7"]
    dict_nguyen = {
        "0": ["Tý", "Ngọ", "Mão", "Dậu"],
        "1": ["Dần", "Thân", "Tỵ", "Hợi"],
        "2": ["Thìn", "Tuất", "Sửu", "Mùi"],
    }
    cuc_so = {
        "Đông Chí": {"loai": "Dương", "so": [1, 7, 4]},
        "Kinh Trập": {"loai": "Dương", "so": [1, 7, 4]},
        "Tiểu Hàn": {"loai": "Dương", "so": [2, 8, 5]},
        "Đại Hàn": {"loai": "Dương", "so": [3, 9, 6]},
        "Xuân Phân": {"loai": "Dương", "so": [3, 9, 6]},
        "Vũ Thủy": {"loai": "Dương", "so": [9, 6, 3]},
        "Thanh Minh": {"loai": "Dương", "so": [4, 1, 7]},
        "Lập Hạ": {"loai": "Dương", "so": [4, 1, 7]},
        "Lập Xuân": {"loai": "Dương", "so": [8, 5, 2]},
        "Cốc Vũ": {"loai": "Dương", "so": [5, 2, 8]},
        "Tiểu Mãn": {"loai": "Dương", "so": [5, 2, 8]},
        "Mang Chủng": {"loai": "Dương", "so": [6, 3, 9]},
        "Hạ Chí": {"loai": "Âm", "so": [9, 3, 6]},
        "Bạch Lộ": {"loai": "Âm", "so": [9, 3, 6]},
        "Tiểu Thử": {"loai": "Âm", "so": [8, 2, 5]},
        "Đại Thử": {"loai": "Âm", "so": [7, 1, 4]},
        "Thu Phân": {"loai": "Âm", "so": [7, 1, 4]},
        "Lập Thu": {"loai": "Âm", "so": [2, 5, 8]},
        "Hàn Lộ": {"loai": "Âm", "so": [6, 9, 3]},
        "Lập Đông": {"loai": "Âm", "so": [6, 9, 3]},
        "Xử Thử": {"loai": "Âm", "so": [1, 4, 7]},
        "Sương Giáng": {"loai": "Âm", "so": [5, 8, 2]},
        "Tiểu Tuyết": {"loai": "Âm", "so": [5, 8, 2]},
        "Đại Tuyết": {"loai": "Âm", "so": [4, 7, 1]},
    }
    luc_thap_hoa_giap = [
        "Giáp Tý",
        "Ất Sửu",
        "Bính Dần",
        "Đinh Mão",
        "Mậu Thìn",
        "Kỷ Tỵ",
        "Canh Ngọ",
        "Tân Mùi",
        "Nhâm Thân",
        "Quý Dậu",
        "Giáp Tuất",
        "Ất Hợi",
        "Bính Tý",
        "Đinh Sửu",
        "Mậu Dần",
        "Kỷ Mão",
        "Canh Thìn",
        "Tân Tỵ",
        "Nhâm Ngọ",
        "Quý Mùi",
        "Giáp Thân",
        "Ất Dậu",
        "Bính Tuất",
        "Đinh Hợi",
        "Mậu Tý",
        "Kỷ Sửu",
        "Canh Dần",
        "Tân Mão",
        "Nhâm Thìn",
        "Quý Tỵ",
        "Giáp Ngọ",
        "Ất Mùi",
        "Bính Thân",
        "Đinh Dậu",
        "Mậu Tuất",
        "Kỷ Hợi",
        "Canh Tý",
        "Tân Sửu",
        "Nhâm Dần",
        "Quý Mão",
        "Giáp Thìn",
        "Ất Tỵ",
        "Bính Ngọ",
        "Đinh Mùi",
        "Mậu Thân",
        "Kỷ Dậu",
        "Canh Tuất",
        "Tân Hợi",
        "Nhâm Tý",
        "Quý Sửu",
        "Giáp Dần",
        "Ất Mão",
        "Bính Thìn",
        "Đinh Tỵ",
        "Mậu Ngọ",
        "Kỷ Mùi",
        "Canh Thân",
        "Tân Dậu",
        "Nhâm Tuất",
        "Quý Hợi",
    ]

    tam_ky_luc_nghi = ["Mậu", "Kỷ", "Canh", "Tân", "Nhâm", "Quý", "Đinh", "Bính", "Ất"]
    tuan_thu_map = [
        "Giáp Tý Mậu",
        "Giáp Tuất Kỷ",
        "Giáp Thân Canh",
        "Giáp Ngọ Tân",
        "Giáp Thìn Nhâm",
        "Giáp Dần Quý",
    ]
    cung_khoi_map = {"Mậu": 1, "Kỷ": 2, "Canh": 3, "Tân": 4, "Nhâm": 5, "Quý": 6}
    cuu_tinh = [
        "Thiên Bồng",
        "Thiên Nhuế",
        "Thiên Xung",
        "Thiên Phụ",
        "Thiên Cầm",
        "Thiên Tâm",
        "Thiên Trụ",
        "Thiên Nhậm",
        "Thiên Anh",
    ]
    dict_bat_mon = {
        "1": "Hưu",
        "2": "Tử",
        "3": "Thương",
        "4": "Đỗ",
        "6": "Khai",
        "7": "Kinh",
        "8": "Sinh",
        "9": "Cảnh",
    }
    vong_mons = ["Hưu", "Sinh", "Thương", "Đỗ", "Cảnh", "Tử", "Kinh", "Khai"]
    vong_tinhs = [
        "Thiên Bồng",
        "Thiên Nhậm",
        "Thiên Xung",
        "Thiên Phụ",
        "Thiên Anh",
        "Thiên Nhuế (Cầm)",
        "Thiên Trụ",
        "Thiên Tâm",
    ]
    vong_than_ban_am = [
        "Bạch Hổ",
        "Lục Hợp",
        "Thái Âm",
        "Đằng Xà",
        "Trực Phù",
        "Cửu Thiên",
        "Cửu Địa",
        "Huyền Vũ",
    ]
    vong_than_ban_duong = [
        "Bạch Hổ",
        "Huyền Vũ",
        "Cửu Địa",
        "Cửu Thiên",
        "Trực Phù",
        "Đằng Xà",
        "Thái Âm",
        "Lục Hợp",
    ]
    vong_than_ban = [
        "Trực Phù",
        "Đằng Xà",
        "Thái Âm",
        "Lục Hợp",
        "Bạch Hổ",
        "Huyền Vũ",
        "Cửu Địa",
        "Cửu Thiên",
    ]
    vong_bat_quai = [1, 8, 3, 4, 9, 2, 7, 6]
    loai = "Âm"
    cuc = 0
    dict = {}

    def __init__(self, year=None, month=None, day=None):
        if not year:
            now = datetime.now()
            year, month, day = now.year, now.month, now.day

        self.day = sxtwl.fromSolar(year, month, day)
        self.nam = ""
        self.thang = ""
        self.ngay = ""

    # ================= SOLAR =================
    def solar(self):
        return {
            "year": self.day.getSolarYear(),
            "month": self.day.getSolarMonth(),
            "day": self.day.getSolarDay(),
            "week": self.WEEK[self.day.getWeek()],
        }

    # ================= LUNAR =================
    def lunar(self, by_chunjie=True):
        return {
            "year": self.day.getLunarYear(by_chunjie),
            "month": self.day.getLunarMonth(),
            "day": self.day.getLunarDay(),
            "is_leap_month": self.day.isLunarLeap(),
        }

    # ================= GAN ZHI =================
    def ganzhi_year(self, by_chunjie=True):
        gz = self.day.getYearGZ(by_chunjie)
        return {"tg": self.GAN[gz.tg], "dz": self.ZHI[gz.dz], "animal": self.SHX[gz.dz]}

    def ganzhi_month(self):
        gz = self.day.getMonthGZ()
        return self.GAN[gz.tg] + self.ZHI[gz.dz]

    def ganzhi_day(self):
        gz = self.day.getDayGZ()
        self.ngay = self.GAN[gz.tg] + "-" + self.ZHI[gz.dz]
        return self.GAN[gz.tg] + " " + self.ZHI[gz.dz]

    def ganzhi_hour(self, hour):
        dTG = self.day.getDayGZ()
        hTG = sxtwl.getShiGz(dTG.tg, hour)
        return self.GAN[hTG.tg] + " " + self.ZHI[hTG.dz]

    # ================= JIE QI =================
    def jieqi(self):
        d = self.day
        while True:
            if d.hasJieQi():
                idx = d.getJieQi()
                if 0 <= idx < 24:
                    jd = d.getJieQiJD()
                    t = sxtwl.JD2DD(jd)
                    return {
                        "name": self.JIEQI[idx],
                        "start_time": f"{t.Y}-{t.M}-{t.D} {t.h}:{t.m}:{round(t.s)}",
                    }
            d = d.before(1)  #

    # ================= OTHER =================
    def constellation(self):
        return self.day.getConstellation()

    def week_index_in_month(self):
        return self.day.getWeekIndex()

    def after(self, n):
        self.day = self.day.after(n)
        return self

    def before(self, n):
        self.day = self.day.before(n)
        return self

    # ================= EXPORT =================
    def to_dict(self):
        return {
            "solar": self.solar(),
            "lunar": self.lunar(),
            "ganzhi_year": self.ganzhi_year(),
            "ganzhi_month": self.ganzhi_month(),
            "ganzhi_day": self.ganzhi_day(),
            "jieqi": self.jieqi(),
        }

    def get_nguyen(self):
        ngay_can_chi = self.ganzhi_day()
        phu_dau = self.get_phu_dau(ngay_can_chi)
        dia_chi_ngay = phu_dau.split(" ")[1]
        for key, value in self.dict_nguyen.items():
            if dia_chi_ngay in value:
                return key
        return -1

    def vi_tri_60(self, can_chi):
        return self.luc_thap_hoa_giap.index(can_chi)

    def get_phu_dau(self, ngay_can_chi):
        can_chi = ngay_can_chi.strip().title()  # Chuẩn hóa

        if can_chi not in self.luc_thap_hoa_giap:
            raise ValueError("Can Chi không hợp lệ")
        vi_tri = self.vi_tri_60(can_chi)
        for i in range(vi_tri, 0, -1):
            can, _ = self.luc_thap_hoa_giap[i % 60].split()
            if can in ("Giáp", "Kỷ"):
                phu_dau = self.luc_thap_hoa_giap[i % 60]
                print("phu dau: ", phu_dau)
                return phu_dau
        raise ValueError("Phù đầu không hợp lệ")

    def get_cuc(self):
        nguyen = self.get_nguyen()
        tiet_khi = self.jieqi()
        name = tiet_khi["name"]
        cuc = self.cuc_so[name]
        kq = {"tiet_khi": name, "loai": cuc["loai"], "cuc": cuc["so"][int(nguyen)]}
        self.loai = cuc["loai"]
        self.cuc = cuc["so"][int(nguyen)]
        print(kq)
        return kq

    def khoi_nguyen(self):
        tiet, loai, cuc = self.get_cuc().values()
        print(loai, cuc)
        cuu_cung = [0, 1, 2, 3, 4, 5, 6, 7, 8]
        n = len(cuu_cung)
        start = int(cuc) - 1

        index = 0
        for i in range(n):
            if loai == "Âm":
                index = (start - i) % n
            elif loai == "Dương":
                index = (start + i) % n

            self.dict[str(cuu_cung[index] + 1)] = self.tam_ky_luc_nghi[i]
            self.vong_luc_nghi.append(self.tam_ky_luc_nghi[i])
        print("ha do: ", self.dict)

    def tinh_tuan_thu_gio(self):
        can_chi_gio = self.ganzhi_hour(self.time)
        vi_tri = self.vi_tri_60(can_chi_gio) + 1  # 1–60
        tuan_index = (vi_tri - 1) // 10  # 0–5
        return self.tuan_thu_map[tuan_index]

    def an_cuu_tinh(self):
        dict_truc_phu = {}
        _, gio_dau, tuan_thu = self.tinh_tuan_thu_gio().split(" ")

        can_gio_hien_tai = self.ganzhi_hour(self.time).split(" ")[0]
        for key, value in self.dict.items():
            if tuan_thu == value:
                print(tuan_thu)
                print(key)
                truc_phu = self.cuu_tinh[int(key) - 1]
                start = int(key)
                dict_truc_phu["thien tinh"] = truc_phu

        for key, value in self.dict.items():
            if value == can_gio_hien_tai:
                vi_tri = int(key)
                dict_truc_phu["vi tri"] = vi_tri
        print("Trục phù: ", dict_truc_phu)
        self.bo_tri_cuu_tinh(dict_truc_phu["thien tinh"], dict_truc_phu["vi tri"])
        self.bo_tri_bat_than(dict_truc_phu["vi tri"])
        self.bo_tri_luc_nghi_thien_tinh(tuan_thu, dict_truc_phu["vi tri"])
        return dict_truc_phu

    def bo_tri_cuu_tinh(self, ten_truc_phu, cung_truc_phu):
        kq = {}
        idx_tinh = self.vong_tinhs.index(ten_truc_phu)
        idx_cung = self.vong_bat_quai.index(cung_truc_phu)
        for i in range(8):
            ten_tinh = self.vong_tinhs[(idx_tinh + i) % 8]
            ten_cung = self.vong_bat_quai[(idx_cung + i) % 8]
            kq[ten_cung] = ten_tinh
        print("bo_tri_cuu_tinh: ", kq)

    def bo_tri_bat_than(self, vi_tri_truc_phu):
        kq = {}
        idx_cung_dau = self.vong_bat_quai.index(int(vi_tri_truc_phu))

        for i in range(8):
            ten_than = self.vong_than_ban[i]
            if self.loai == "Dương":
                cung_hien_tai = self.vong_bat_quai[(idx_cung_dau + i) % 8]
            else:
                cung_hien_tai = self.vong_bat_quai[(idx_cung_dau - i) % 8]
            kq[cung_hien_tai] = ten_than

        print("bat than: ", kq)

    def bo_tri_luc_nghi_thien_tinh(self, tuan_thu, vi_tri_dau):
        kq = {}
        vong_luc_nghi = []
        start = self.vong_bat_quai.index(vi_tri_dau)
        for i, _ in enumerate(self.vong_bat_quai):
            vi_tri = self.vong_bat_quai[(start + i) % 8]
            ten_luc_nghi = self.dict[str(vi_tri)]
            vong_luc_nghi.append(ten_luc_nghi)

        # print(vong_luc_nghi)
        idx_tuan_thu = vong_luc_nghi.index(tuan_thu)
        for i in range(8):
            ten_luc_tam = vong_luc_nghi[(idx_tuan_thu + i) % 8]
            vi_tri = self.vong_bat_quai[(start + i) % 8]
            kq[vi_tri] = ten_luc_tam
        print(kq)

    def an_bat_mon(self):
        start = 0
        bat_mon = ""
        [_, gio_dau, tuan_thu] = self.tinh_tuan_thu_gio().split(" ")

        gio_hien_tai = self.ganzhi_hour(self.time).split(" ")[1]
        for key, value in self.dict.items():
            if tuan_thu == value:
                bat_mon = self.dict_bat_mon[key]
                start = int(key)

        inx_dau = self.ZHI.index(gio_dau)
        inx_hien = self.ZHI.index(gio_hien_tai)
        n = (inx_hien - inx_dau) % 12
        for i in range(n):
            if self.loai == "Dương":
                start += 1
                if start > 9:
                    start = 1
            else:
                start -= 1
                if start < 1:
                    start = 9
        print("truc_su_chay: ", {start: bat_mon})
        self.bo_tri_bat_mon(bat_mon, start)
        return start

    def bo_tri_bat_mon(self, ten_truc_su, cung_truc_su):
        kq = {}
        idx_mon = self.vong_mons.index(ten_truc_su)
        idx_cung = self.vong_bat_quai.index(cung_truc_su)
        for i in range(8):
            ten_mon = self.vong_mons[(idx_mon + i) % 8]
            ten_cung = self.vong_bat_quai[(idx_cung + i) % 8]
            kq[ten_cung] = ten_mon
        print("bo_tri_bat_mon: ", kq)

    # def truc_phu_va_truc_su(self):
    #     truc_phu = cuu_tinh[0]
    #     truc_su = bat_mon[0]
    #     return truc_phu, truc_su


ngay_thang = input("Nhập ngay thang: ")
tach = ngay_thang.split("-")
ngay = int(tach[0])
thang = int(tach[1])
nam = int(tach[2])
cal = LunarCalendar(nam, thang, ngay)

print(cal.solar())
print("am: ", cal.lunar(False))
print("nam: ", cal.ganzhi_year())
print("thang: ", cal.ganzhi_month())
print("ngay: ", cal.ganzhi_day())
print(cal.get_nguyen())
print(cal.khoi_nguyen())
print(cal.tinh_tuan_thu_gio())
print(cal.an_bat_mon())
print(cal.an_cuu_tinh())


# print("tiết khí:", cal.jieqi())

# lấy giờ can chi
print("gio: ", cal.ganzhi_hour(cal.time))

# lấy ngày tiếp theo
# print(cal.after(1).solar())

# print(cal.to_dict())
