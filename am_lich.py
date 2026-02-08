from fastapi import FastAPI
from lunardate import LunarDate
import sxtwl
from luna import LunarCalendar

app = FastAPI()

GAN = "Giáp Ất Bính Đinh Mậu Kỷ Canh Tân Nhâm Quý".split()
ZHI = "Tý Sửu Dần Mão Thìn Tỵ Ngọ Mùi Thân Dậu Tuất Hợi".split()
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

TUAN_KHONG = {
    0: ("Tuất", "Hợi"),
    1: ("Thân", "Dậu"),
    2: ("Ngọ", "Mùi"),
    3: ("Thìn", "Tỵ"),
    4: ("Dần", "Mão"),
    5: ("Tý", "Sửu"),
    6: ("Tuất", "Hợi"),
    7: ("Thân", "Dậu"),
    8: ("Ngọ", "Mùi"),
    9: ("Thìn", "Tỵ"),
}


@app.get("/lich")
def lich_api(year: int, month: int, day: int, hour: int = 12):

    lunar = LunarDate.fromSolarDate(year, month, day)
    d = sxtwl.fromSolar(year, month, day)

    ygz = d.getYearGZ()
    mgz = d.getMonthGZ()
    dgz = d.getDayGZ()
    hgz = sxtwl.getShiGz(dgz.tg, hour)

    return {
        "am_lich": {
            "year": lunar.year,
            "month": lunar.month,
            "day": lunar.day,
            "leap": lunar.isLeapMonth,
        },
        "can_chi": {
            "year": f"{GAN[ygz.tg]} {ZHI[ygz.dz]}",
            "month": f"{GAN[mgz.tg]} {ZHI[mgz.dz]}",
            "day": f"{GAN[dgz.tg]} {ZHI[dgz.dz]}",
            "hour": f"{GAN[hgz.tg]} {ZHI[hgz.dz]}",
        },
        "tiet_khi": "abc",
        "tuan_khong": TUAN_KHONG[dgz.tg],
    }
