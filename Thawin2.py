# แก้ไขรายการให้ถูกต้องตามไวยากรณ์ Python
province = [
    "กรุงเทพมหานคร", "กาฬสินธุ์", "กาญจนบุรี", "จันทบุรี", "ฉะเชิงเทรา",
    "ชลบุรี", "พะเยา", "ชุมพร", "ชัยนาท", "ขอนแก่น", "ชัยภูมิ",
    "ยโสธร", "นครพนม", "นครราชสีมา", "เชียงใหม่"
]

# เปลี่ยนค่าตามที่โจทย์กำหนด
province[province.index("กรุงเทพมหานคร")] = "Bangkok"
province[province.index("นครราชสีมา")] = "Korat"
province[province.index("ฉะเชิงเทรา")] = "Paet Riw"
province[province.index("ชลบุรี")] = "Chon bur"
province[province.index("ชุมพร")] = "Chum porn"

# แสดงผลลัพธ์
print(province)