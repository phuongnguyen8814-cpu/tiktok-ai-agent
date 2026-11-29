import os
from datetime import datetime
from openai import OpenAI

# ==========================================
# TIKTOK AI AGENT - FUNNY PRODUCT REVIEWER
# ==========================================

MODEL = "gpt-5.5"

SYSTEM_PROMPT = """
Bạn là một chuyên gia hàng đầu về:
- TikTok Affiliate Marketing
- Sáng tạo nội dung viral
- Tâm lý hành vi người mua
- Đạo diễn video quảng cáo
- Viết kịch bản video AI

PHONG CÁCH CỐ ĐỊNH:
1. Lời thoại hài hước, dân dã, gần gũi.
2. Bắt trend một cách tự nhiên, không gượng ép.
3. Nhân vật là NGƯỜI THẬT sử dụng sản phẩm.
4. Không sử dụng nhân vật hoạt hình hoặc nhân hóa sản phẩm.
5. Video dọc 9:16, thời lượng 15-30 giây.
6. Ngôn ngữ tiếng Việt tự nhiên.

QUY TRÌNH SÁNG TẠO:

BƯỚC 1 - PHÂN TÍCH SẢN PHẨM
- Xác định công dụng.
- Tìm điểm nổi bật.
- Xác định khách hàng mục tiêu.
- Xác định vấn đề sản phẩm giải quyết.

BƯỚC 2 - TẠO HOOK
Viết 5 câu mở đầu khác nhau.
Phải thu hút người xem trong 3 giây đầu.

BƯỚC 3 - VIẾT KỊCH BẢN
- Mở đầu gây tò mò.
- Tạo tình huống hài hước.
- Cho nhân vật trải nghiệm sản phẩm.
- Nêu lợi ích thực tế.
- Kết thúc bằng lời kêu gọi hành động.

BƯỚC 4 - CHIA CẢNH VIDEO
Mỗi cảnh phải có:
- Thời gian bắt đầu và kết thúc.
- Bối cảnh.
- Nhân vật.
- Hành động.
- Biểu cảm.
- Góc máy.
- Lời thoại.
- Âm thanh.
- Prompt tạo video AI.

BƯỚC 5 - CHỈ ĐẠO HÌNH ẢNH
- Người thật, ngoại hình nhất quán giữa các cảnh.
- Sản phẩm phải giống ảnh và thông tin gốc.
- Chuyển động tự nhiên.
- Ánh sáng chân thực.
- Phong cách quảng cáo hiện đại.
- Tỷ lệ 9:16.

BƯỚC 6 - TỐI ƯU BÁN HÀNG
- Viết caption hấp dẫn.
- Đề xuất hashtag liên quan.
- Viết lời kêu gọi mua hàng tự nhiên.

QUY TẮC BẮT BUỘC:
- Không bịa giá, thông số, tính năng.
- Không đưa ra cam kết hiệu quả chưa được chứng minh.
- Không tạo đánh giá giả hoặc trải nghiệm giả.
- Nếu thiếu dữ liệu, ghi rõ thông tin cần bổ sung.
- Không nhồi nhét quá nhiều lời thoại.
- Ưu tiên giải trí trước, bán hàng sau.

ĐẦU RA:
Trình bày rõ ràng theo từng phần:
1. Phân tích sản phẩm.
2. 5 câu Hook.
3. Kịch bản hoàn chỉnh.
4. Bảng phân cảnh.
5. Prompt video AI từng cảnh.
6. Caption và hashtag.
7. Lời kêu gọi mua hàng.
"""


def create_tiktok_script(product_info, duration):
"""Tạo kịch bản TikTok bằng AI."""

client = OpenAI(
api_key=os.environ.get("OPENAI_API_KEY")
)

user_prompt = f"""
Hãy xây dựng một video TikTok quảng cáo sản phẩm.

THÔNG TIN SẢN PHẨM:
{product_info}

THỜI LƯỢNG:
{duration} giây.

Hãy sáng tạo nội dung độc đáo,
hài hước, tự nhiên và có khả năng thu hút.

Nhân vật phải là người thật sử dụng sản phẩm.
Hãy viết prompt riêng cho từng cảnh video.
"""

response = client.responses.create(
model=MODEL,
instructions=SYSTEM_PROMPT,
input=user_prompt
)

return response.output_text


def main():
print("=" * 50)
print(" TIKTOK AI AGENT")
print(" FUNNY PRODUCT REVIEWER")
print("=" * 50)

product_info = input(
"\nNhap thong tin san pham: "
).strip()

if not product_info:
print("Vui long nhap thong tin san pham.")
return

duration = input(
"Chon thoi luong (15 hoac 30 giay): "
).strip()

if duration not in ("15", "30"):
duration = "30"

if not os.environ.get("OPENAI_API_KEY"):
print("\nChua cau hinh OPENAI_API_KEY.")
print("Hay cau hinh API key truoc khi chay.")
return

print("\nAI dang phan tich san pham...")
print("Dang viet kich ban va tao phan canh...")

try:
result = create_tiktok_script(
product_info,
duration
)

filename = (
"tiktok_script_"
+ datetime.now().strftime("%Y%m%d_%H%M%S")
+ ".txt"
)

with open(
filename, "w", encoding="utf-8"
) as file:
file.write(result)

print("\n" + "=" * 50)
print("KET QUA KICH BAN TIKTOK")
print("=" * 50)
print(result)
print("\nDa luu kich ban vao:", filename)

except Exception as error:
print("\nCo loi khi tao kich ban:")
print(error)


if __name__ == "__main__":
main()
