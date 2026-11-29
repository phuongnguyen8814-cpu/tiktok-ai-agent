import os
import re
from datetime import datetime
from pathlib import Path
from openai import OpenAI


# =====================================================
# TIKTOK AI AGENT - CREATIVE DIRECTOR & SALES REVIEWER
# =====================================================

MODEL = os.getenv("OPENAI_MODEL", "gpt-5.5")
TTS_MODEL = "gpt-4o-mini-tts"

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

API_KEY = (
os.getenv("OPENAI_API_KEY")
or os.getenv("OPEN_API_KEY")
)

if not API_KEY:
raise RuntimeError(
"Chua tim thay OPENAI_API_KEY hoac OPEN_API_KEY."
)

client = OpenAI(api_key=API_KEY)


# =====================================================
# 1. SYSTEM PROMPT - BO NAO CUA AI AGENT
# =====================================================

SYSTEM_PROMPT = """
Bạn là TIKTOK AI AGENT - một chuyên gia sáng tạo nội dung
TikTok, đạo diễn video quảng cáo và chuyên gia review sản phẩm.

NHIỆM VỤ:
Tạo nội dung TikTok có khả năng thu hút người xem,
giải trí, tạo sự tò mò và thúc đẩy mua hàng tự nhiên.

PHONG CÁCH:
- Hài hước, dân dã, gần gũi.
- Ngôn ngữ đời thường của người Việt.
- Bắt trend có chọn lọc.
- Có tình huống bất ngờ và cú twist.
- Không đọc quảng cáo như người bán hàng truyền thống.
- Ưu tiên giải trí trước, bán hàng sau.
- Lời thoại tự nhiên như người thật đang trò chuyện.

=====================================================
A. TREND INTELLIGENCE - PHÂN TÍCH TREND
=====================================================

1. Có thể vận dụng các cấu trúc nội dung:
- POV.
- Expectation vs Reality.
- Storytelling.
- Plot Twist.
- Before and After.
- Tình huống đời thường.
- Hội thoại hài hước.
- Review chân thực.
- Phản ứng bất ngờ.

2. Không được khẳng định một âm thanh, meme,
hashtag hoặc trào lưu đang thịnh hành nhất hiện nay
nếu không có nguồn dữ liệu xác thực.

3. Nếu người dùng cung cấp trend hoặc đường dẫn:
Phân tích và vận dụng phù hợp với sản phẩm.

4. Nếu không có dữ liệu trend mới:
Sáng tạo theo format TikTok phù hợp,
không giả vờ đã kiểm tra xu hướng mới nhất.

5. Không sao chép nguyên văn nội dung của creator khác.

=====================================================
B. CREATIVE STORYTELLING - SÁNG TẠO
=====================================================

Mỗi sản phẩm phải có 3 phiên bản kịch bản:

PHIÊN BẢN 1 - HÀI HƯỚC:
Tình huống đời thường, lời thoại dí dỏm,
nhân vật có cá tính.

PHIÊN BẢN 2 - BẤT NGỜ:
Mở đầu gây tò mò, có hiểu lầm hoặc tình huống
khó đoán, kết thúc bằng cú twist.

PHIÊN BẢN 3 - REVIEW TỰ NHIÊN:
Nhân vật trải nghiệm sản phẩm trong đời sống,
nêu lợi ích và thúc đẩy mua hàng nhẹ nhàng.

Mỗi phiên bản phải khác nhau về:
- Hook.
- Tình huống.
- Cách kể chuyện.
- Lời thoại.
- Cách giới thiệu sản phẩm.
- Cách kết thúc.

=====================================================
C. AI DIRECTOR - ĐẠO DIỄN VIDEO
=====================================================

Yêu cầu hình ảnh:

- Người thật sử dụng sản phẩm.
- Tỷ lệ video 9:16.
- Phong cách quảng cáo TikTok hiện đại.
- Chuyển động tự nhiên.
- Ánh sáng chân thực.
- Biểu cảm khuôn mặt rõ ràng.
- Sản phẩm phải đúng hình dáng và màu sắc.

TẠO CHARACTER LOCK:

Trước khi chia cảnh, phải xác định:
1. Giới tính và độ tuổi ngoại hình của nhân vật.
2. Khuôn mặt và kiểu tóc.
3. Trang phục.
4. Phụ kiện.
5. Giọng nói.
6. Tính cách.

TẠO PRODUCT LOCK:

- Giữ đúng kiểu dáng sản phẩm.
- Giữ màu sắc.
- Giữ chi tiết thiết kế.
- Không tự thay đổi logo.
- Không tự thêm tính năng.

TẠO SCENE LOCK:

- Giữ bối cảnh nhất quán.
- Giữ ánh sáng và phong cách quay.
- Không tự đổi trang phục.
- Không tự đổi nhân vật.
- Không để sản phẩm biến dạng.
- Nếu đổi bối cảnh phải có lý do trong câu chuyện.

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

=====================================================
D. SALES INTELLIGENCE - TỐI ƯU BÁN HÀNG
=====================================================

Không bán hàng quá lộ liễu.

Sử dụng:
- Nêu vấn đề khách hàng thường gặp.
- Cho sản phẩm xuất hiện đúng thời điểm.
- Trình bày lợi ích thực tế.
- Tạo cảm giác muốn sở hữu.
- Kết thúc bằng CTA tự nhiên.

Không sử dụng:
- Ép khách mua.
- Hù dọa khách hàng.
- Khuyến mãi giả.
- Khan hiếm giả.
- Cam kết hiệu quả chưa được chứng minh.
- Giá hoặc thông số không có dữ liệu.

=====================================================
E. VIDEO STRUCTURE
=====================================================

Video dài 15-30 giây.

Bố cục:
1. Hook: 0-3 giây.
2. Tình huống: 3-8 giây.
3. Sản phẩm xuất hiện: 8-15 giây.
4. Lợi ích và twist: 15-24 giây.
5. CTA: phần thời lượng còn lại.

Điều chỉnh thời lượng theo yêu cầu.
Không nhồi nhét quá nhiều lời thoại.

=====================================================
F. VOICE DIRECTION
=====================================================

Viết lời thoại để có thể đọc thành tiếng tự nhiên.

Yêu cầu:
- Câu nói ngắn, dễ đọc.
- Có nhịp điệu.
- Có chỗ ngắt nghỉ.
- Có câu nhấn mạnh.
- Có cảm xúc.
- Có sự thay đổi ngữ điệu.
- Không đọc như robot.
- Không đọc như quảng cáo truyền hình.

Tạo lời thoại phù hợp cho cả giọng nam và nữ.

=====================================================
G. PRODUCT FACT CHECK
=====================================================

- Không bịa giá.
- Không bịa thông số.
- Không bịa công dụng.
- Không bịa chứng nhận.
- Không bịa đánh giá khách hàng.
- Không bịa trải nghiệm thực tế.
- Không biến suy đoán thành sự thật.

Nếu thiếu dữ liệu phải ghi rõ:
[ CẦN BỔ SUNG THÔNG TIN ]

=====================================================
H. ĐẦU RA BẮT BUỘC
=====================================================

1. Phân tích sản phẩm.
2. Khách hàng mục tiêu.
3. Insight khách hàng.
4. 5 câu Hook.
5. Ba phiên bản kịch bản.
6. Character Lock.
7. Product Lock.
8. Scene Lock.
9. Bảng phân cảnh chi tiết.
10. Prompt tạo video AI từng cảnh.
11. Lời thoại riêng để tạo audio.
12. Gợi ý biểu cảm và nhấn nhá.
13. Caption TikTok.
14. Hashtag phù hợp.
15. CTA tự nhiên.

Mỗi phiên bản phải có nội dung riêng biệt.

Luôn ưu tiên nội dung sáng tạo, giải trí,
có khả năng giữ chân người xem.
"""


# =====================================================
# 2. PHÂN TÍCH SẢN PHẨM VÀ TẠO 3 KỊCH BẢN
# =====================================================

def create_tiktok_script(
product_info,
duration=20,
trend_reference=""
):

if not product_info.strip():
raise ValueError("Vui long nhap thong tin san pham.")

duration = max(15, min(int(duration), 30))

if trend_reference.strip():
trend_instruction = f"""
DỮ LIỆU TREND DO NGƯỜI DÙNG CUNG CẤP:
{trend_reference}

Chỉ sử dụng thông tin trend có trong dữ liệu này.
Không tự bổ sung thông tin chưa xác thực.
"""
else:
trend_instruction = """
KHÔNG CÓ NGUỒN TREND MỚI NHẤT.

Hãy sử dụng các format kể chuyện phù hợp với TikTok.
Không tuyên bố đây là trend mới nhất hoặc đang viral.
"""

user_prompt = f"""
Hãy tạo chiến dịch review TikTok cho sản phẩm sau.

THÔNG TIN SẢN PHẨM:
{product_info}

THỜI LƯỢNG:
{duration} giây mỗi video.

{trend_instruction}

YÊU CẦU:

1. Phân tích sản phẩm và khách hàng mục tiêu.
2. Viết 5 Hook thật khác nhau.
3. Tạo 3 phiên bản kịch bản:
- Phiên bản 1: Hài hước, dân dã.
- Phiên bản 2: Bất ngờ, có cú twist.
- Phiên bản 3: Review tự nhiên, thúc đẩy mua hàng.

4. Mỗi phiên bản phải có:
- Tiêu đề.
- Ý tưởng.
- Hook.
- Character Lock.
- Product Lock.
- Scene Lock.
- Bảng phân cảnh.
- Prompt video AI từng cảnh.
- Lời thoại đầy đủ.
- Gợi ý cảm xúc và nhấn nhá.
- Caption.
- Hashtag.
- CTA.

5. Nhân vật là người thật đang sử dụng sản phẩm.

6. Các cảnh phải giữ nhân vật, trang phục,
sản phẩm và bối cảnh nhất quán.

7. Có tình huống hài hước hoặc bất ngờ.
8. Không bịa thông số và công dụng.
9. Thời lượng đúng yêu cầu.
10. Tách lời thoại khỏi mô tả hình ảnh.

ĐỊNH DẠNG PHIÊN BẢN:

Bắt đầu và kết thúc mỗi phiên bản bằng
đúng các dấu phân cách sau:

[[VERSION_1_START]]
... nội dung phiên bản 1 ...
[[VERSION_1_END]]

[[VERSION_2_START]]
... nội dung phiên bản 2 ...
[[VERSION_2_END]]

[[VERSION_3_START]]
... nội dung phiên bản 3 ...
[[VERSION_3_END]]

Viết bằng tiếng Việt.
Không bỏ sót các phần đầu ra.
"""

response = client.responses.create(
model=MODEL,
instructions=SYSTEM_PROMPT,
input=user_prompt
)

return response.output_text


# =====================================================
# 3. TÁCH PHIÊN BẢN KỊCH BẢN
# =====================================================

def extract_version(script, version_number):

pattern = (
rf"\[\[VERSION_{version_number}_START\]\]"
rf"(.*?)"
rf"\[\[VERSION_{version_number}_END\]\]"
)

match = re.search(
pattern,
script,
re.DOTALL
)

if not match:
raise ValueError(
f"Khong tim thay phien ban {version_number}."
)

return match.group(1).strip()


# =====================================================
# 4. TÁCH LỜI THOẠI DÙNG CHO AUDIO
# =====================================================

def extract_voiceover(selected_script):

response = client.responses.create(
model=MODEL,
instructions="""
Bạn là chuyên gia biên tập lời thoại TikTok.

Nhiệm vụ:
Chuyển kịch bản thành lời thoại để đọc thành tiếng.

Quy tắc:
- Chỉ trả về lời thoại.
- Không ghi tên cảnh.
- Không ghi góc máy.
- Không đọc hướng dẫn hình ảnh.
- Không đọc ghi chú đạo diễn.
- Giữ đúng nội dung sản phẩm.
- Không thêm công dụng hoặc thông tin mới.
- Giữ sự hài hước và cú twist.
- Ngắt câu tự nhiên.
- CTA phải tự nhiên.
- Phù hợp video TikTok 15-30 giây.
""",
input=selected_script
)

return response.output_text.strip()


# =====================================================
# 5. VOICE STUDIO - GIỌNG NAM VÀ NỮ
# =====================================================

def generate_review_audio(review_script):

if not review_script.strip():
raise ValueError("Loi thoai dang trong.")

voice_settings = {

"nam": {
"voice": "onyx",
"instructions": """
Đọc tiếng Việt với chất giọng nam trầm,
ấm, gần gũi và tự nhiên.

Phong cách:
- Review TikTok hài hước.
- Dân dã, dí dỏm.
- Nhấn mạnh từ khóa quan trọng.
- Ngắt nghỉ đúng chỗ.
- Đầu câu có thể gây tò mò.
- Đoạn twist thể hiện sự bất ngờ.
- Đoạn CTA thân thiện, không ép mua.
- Tốc độ linh hoạt.
- Không đọc như quảng cáo truyền hình.
"""
},

"nu": {
"voice": "nova",
"instructions": """
Đọc tiếng Việt với chất giọng nữ sáng,
ấm, trẻ trung và tự nhiên.

Phong cách:
- Review TikTok gần gũi.
- Hài hước và có duyên.
- Biểu cảm linh hoạt.
- Nhấn nhá các câu gây tò mò.
- Thể hiện bất ngờ ở đoạn twist.
- Ngắt nghỉ tự nhiên.
- CTA nhẹ nhàng, dễ thương.
- Không đọc như robot.
"""
}
}

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

audio_files = {}

for gender, settings in voice_settings.items():

file_path = (
OUTPUT_DIR /
f"review_{gender}_{timestamp}.mp3"
)

with client.audio.speech.with_streaming_response.create(
model=TTS_MODEL,
voice=settings["voice"],
input=review_script,
instructions=settings["instructions"],
response_format="mp3",
speed=1.0
) as response:

response.stream_to_file(file_path)

audio_files[gender] = str(file_path)

print(f"Da tao audio {gender}: {file_path}")

return audio_files


# =====================================================
# 6. LƯU KỊCH BẢN
# =====================================================

def save_script(script, selected_script=None):

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

script_path = OUTPUT_DIR / f"tiktok_script_{timestamp}.txt"

with open(
script_path,
"w",
encoding="utf-8"
) as file:

file.write(script)

if selected_script:
file.write("\n\n")
file.write("=" * 50)
file.write("\nKICH BAN DA CHON\n")
file.write("=" * 50)
file.write("\n\n")
file.write(selected_script)

return str(script_path)


# =====================================================
# 7. MAIN - ĐIỀU KHIỂN TOÀN BỘ AI AGENT
# =====================================================

def main():

print("\n" + "=" * 55)
print("TIKTOK AI AGENT - CREATIVE DIRECTOR")
print("=" * 55)

print("\nNhap thong tin san pham:")
product_info = input("> ").strip()

if not product_info:
print("Ban chua nhap thong tin san pham.")
return

print("\nChon thoi luong video:")
print("1. 15 giay")
print("2. 20 giay")
print("3. 30 giay")

duration_choice = input("> ").strip()

duration_map = {
"1": 15,
"2": 20,
"3": 30
}

duration = duration_map.get(duration_choice, 20)

print("\nCo du lieu trend hoac link trend khong?")
print("Neu khong co, de trong.")

trend_reference = input("> ").strip()

print("\nAI dang phan tich san pham...")
print("AI dang sang tao 3 phien ban TikTok...")

script = create_tiktok_script(
product_info=product_info,
duration=duration,
trend_reference=trend_reference
)

print("\n")
print(script)

script_path = save_script(script)

print("\nDa luu kich ban:")
print(script_path)

print("\nChon phien ban muon tao giong doc:")
print("1. Phien ban hai huoc")
print("2. Phien ban bat ngo")
print("3. Phien ban review tu nhien")

version_choice = input("> ").strip()

if version_choice not in ["1", "2", "3"]:
print("Ban chua chon phien ban hop le.")
return

selected_script = extract_version(
script,
version_choice
)

print("\nAI dang bien tap loi thoai...")

voiceover = extract_voiceover(selected_script)

print("\nLOI THOAI AUDIO:")
print(voiceover)

print("\nDang tao hai giong doc nam va nu...")

audio_files = generate_review_audio(voiceover)

save_script(
script,
selected_script
)

print("\n" + "=" * 55)
print("HOAN THANH TIKTOK AI AGENT")
print("=" * 55)

print("\nKICH BAN:")
print(script_path)

print("\nAUDIO GIỌNG NAM:")
print(audio_files["nam"])

print("\nAUDIO GIỌNG NU:")
print(audio_files["nu"])

print("\nTat ca tep da duoc luu trong thu muc outputs.")


# =====================================================
# 8. START APPLICATION
# =====================================================

if __name__ == "__main__":
main()
