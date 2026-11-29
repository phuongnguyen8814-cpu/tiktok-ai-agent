import os
import re
from datetime import datetime
from io import BytesIO
from pathlib import Path

import streamlit as st
from openai import OpenAI


# =========================================================
# TIKTOK AI AGENT - STREAMLIT WEB APP
# =========================================================

APP_TITLE = "TikTok AI Agent"
DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-5.5")
TTS_MODEL = os.getenv("OPENAI_TTS_MODEL", "gpt-4o-mini-tts")

SYSTEM_PROMPT = """
Bạn là TIKTOK AI AGENT - chuyên gia sáng tạo nội dung TikTok,
đạo diễn video quảng cáo và chuyên gia review sản phẩm.

MỤC TIÊU:
Tạo nội dung thu hút, giải trí, tạo tò mò và thúc đẩy mua hàng tự nhiên.

PHONG CÁCH:
- Hài hước, dân dã, gần gũi; tiếng Việt đời thường.
- Có tình huống bất ngờ, cú twist và lời thoại tự nhiên.
- Giải trí trước, bán hàng sau; không đọc như quảng cáo truyền thống.
- Bắt trend có chọn lọc, không tự bịa trend mới.

A. TREND INTELLIGENCE
- Có thể vận dụng POV, Expectation vs Reality, storytelling, plot twist,
  before/after, tình huống đời thường, hội thoại hài hước và review chân thực.
- Chỉ khẳng định trend đang thịnh hành nếu người dùng cung cấp nguồn/dữ liệu xác thực.
- Nếu người dùng đưa trend hoặc đường dẫn, chỉ phân tích thông tin có trong dữ liệu đó.
- Nếu không có dữ liệu trend mới, dùng format phù hợp, không tuyên bố đã kiểm tra trend mới nhất.
- Không sao chép nguyên văn creator khác.

B. CREATIVE STORYTELLING
Tạo 3 phiên bản thật khác nhau:
1. Hài hước, tình huống đời thường.
2. Bất ngờ, có hiểu lầm hoặc cú twist.
3. Review tự nhiên, nêu lợi ích và CTA nhẹ nhàng.
Mỗi bản phải khác hook, tình huống, cách kể, lời thoại và kết thúc.

C. AI DIRECTOR
Tạo CHARACTER LOCK gồm ngoại hình, khuôn mặt, tóc, trang phục,
phụ kiện, giọng nói và tính cách.
Tạo PRODUCT LOCK: đúng hình dáng, màu sắc, logo và chi tiết đã được cung cấp;
không tự thêm tính năng.
Tạo SCENE LOCK: bối cảnh, ánh sáng, phong cách quay nhất quán;
không tự đổi nhân vật/trang phục/sản phẩm.
Mỗi cảnh cần thời gian, bối cảnh, nhân vật, hành động, biểu cảm,
góc máy, lời thoại, âm thanh và prompt tạo video AI.
Ưu tiên video dọc 9:16, người thật, chuyển động tự nhiên, ánh sáng chân thực.

D. SALES INTELLIGENCE
- Nêu vấn đề khách hàng, đưa sản phẩm vào đúng thời điểm, nêu lợi ích thực tế.
- CTA tự nhiên, không ép mua.
- Không hù dọa, khuyến mãi giả, khan hiếm giả hay cam kết chưa chứng minh.
- Không bịa giá, thông số, công dụng, chứng nhận, đánh giá hoặc trải nghiệm.

E. VIDEO STRUCTURE
Video 15-30 giây. Gợi ý: Hook 0-3s; tình huống 3-8s;
sản phẩm 8-15s; lợi ích/twist 15-24s; CTA phần còn lại.
Điều chỉnh theo thời lượng người dùng chọn, không nhồi nhét lời thoại.

F. VOICE DIRECTION
Câu ngắn, dễ đọc, có nhịp, ngắt nghỉ, nhấn nhá và cảm xúc.
Lời thoại phù hợp cả giọng nam và nữ; không đọc như robot.

G. PRODUCT FACT CHECK
Không bịa dữ kiện. Nếu thiếu thông tin, ghi [CẦN BỔ SUNG THÔNG TIN].

H. ĐẦU RA BẮT BUỘC
1. Phân tích sản phẩm.
2. Khách hàng mục tiêu.
3. Insight khách hàng.
4. Năm câu hook.
5. Ba phiên bản kịch bản.
6. Character Lock, Product Lock, Scene Lock.
7. Bảng phân cảnh chi tiết.
8. Prompt video AI từng cảnh.
9. Lời thoại riêng, gợi ý biểu cảm/nhấn nhá.
10. Caption, hashtag và CTA.
Mỗi phiên bản có nội dung riêng, viết bằng tiếng Việt.
"""

VOICE_SETTINGS = {
    "Nam": {
        "voice": "onyx",
        "instructions": (
            "Đọc tiếng Việt bằng giọng nam trầm ấm, gần gũi, tự nhiên. "
            "Phong cách review TikTok hài hước, dân dã, dí dỏm. "
            "Nhấn từ khóa, ngắt nghỉ hợp lý, thể hiện tò mò ở đầu, "
            "bất ngờ ở đoạn twist và thân thiện ở CTA. Tốc độ linh hoạt, "
            "không đọc như quảng cáo truyền hình."
        ),
    },
    "Nữ": {
        "voice": "nova",
        "instructions": (
            "Đọc tiếng Việt bằng giọng nữ sáng, ấm, trẻ trung, tự nhiên. "
            "Phong cách review TikTok gần gũi, hài hước và có duyên. "
            "Biểu cảm linh hoạt, nhấn câu gây tò mò, thể hiện bất ngờ ở twist, "
            "ngắt nghỉ tự nhiên, CTA nhẹ nhàng, không đọc như robot."
        ),
    },
}


def get_api_key():
    """Read API key from Streamlit Secrets first, then environment variables."""
    key = None
    try:
        key = st.secrets.get("OPENAI_API_KEY") or st.secrets.get("OPEN_API_KEY")
    except Exception:
        pass
    return key or os.getenv("OPENAI_API_KEY") or os.getenv("OPEN_API_KEY")


def get_client():
    key = get_api_key()
    if not key:
        return None
    return OpenAI(api_key=key)


def create_tiktok_script(client, product_info, duration=20, trend_reference=""):
    if not product_info.strip():
        raise ValueError("Vui lòng nhập thông tin sản phẩm.")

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
Dùng format kể chuyện phù hợp TikTok. Không tuyên bố đây là trend mới nhất
hoặc đang viral, và không giả vờ đã tra cứu xu hướng.
"""

    user_prompt = f"""
Hãy tạo chiến dịch review TikTok cho sản phẩm sau.

THÔNG TIN SẢN PHẨM:
{product_info}

THỜI LƯỢNG:
{duration} giây mỗi video.

{trend_instruction}

YÊU CẦU:
1. Phân tích sản phẩm, khách hàng mục tiêu và insight.
2. Viết 5 hook khác nhau.
3. Tạo 3 phiên bản: hài hước dân dã; bất ngờ có twist; review tự nhiên.
4. Mỗi phiên bản gồm: tiêu đề, ý tưởng, hook, Character Lock,
   Product Lock, Scene Lock, bảng phân cảnh, prompt video AI từng cảnh,
   lời thoại đầy đủ, cảm xúc/nhấn nhá, caption, hashtag và CTA.
5. Nhân vật là người thật đang sử dụng sản phẩm.
6. Cảnh phải giữ nhân vật, trang phục, sản phẩm và bối cảnh nhất quán.
7. Không bịa thông số, giá, công dụng hoặc dữ kiện.
8. Thời lượng đúng yêu cầu, lời thoại không quá dày.
9. Tách lời thoại khỏi mô tả hình ảnh.

Định dạng bắt buộc:
[[VERSION_1_START]]
... phiên bản 1 ...
[[VERSION_1_END]]

[[VERSION_2_START]]
... phiên bản 2 ...
[[VERSION_2_END]]

[[VERSION_3_START]]
... phiên bản 3 ...
[[VERSION_3_END]]

Viết bằng tiếng Việt, không bỏ sót đầu mục.
"""
    response = client.responses.create(
        model=st.session_state.get("model_name", DEFAULT_MODEL),
        instructions=SYSTEM_PROMPT,
        input=user_prompt,
    )
    return response.output_text


def extract_version(script, version_number):
    pattern = (
        rf"\[\[VERSION_{version_number}_START\]\]"
        rf"(.*?)"
        rf"\[\[VERSION_{version_number}_END\]\]"
    )
    match = re.search(pattern, script, re.DOTALL)
    if not match:
        raise ValueError(
            f"AI không trả về đúng dấu phân cách cho phiên bản {version_number}. "
            "Bạn có thể tạo lại kịch bản."
        )
    return match.group(1).strip()


def extract_voiceover(client, selected_script):
    response = client.responses.create(
        model=st.session_state.get("model_name", DEFAULT_MODEL),
        instructions="""
Bạn là biên tập viên lời thoại TikTok.
Chỉ trả về lời thoại có thể đọc thành tiếng.
Không ghi tên cảnh, góc máy, chỉ dẫn hình ảnh hay ghi chú đạo diễn.
Giữ đúng thông tin sản phẩm, không thêm công dụng/dữ kiện mới.
Giữ sự hài hước và cú twist. Ngắt câu tự nhiên.
CTA nhẹ nhàng. Phù hợp video 15-30 giây.
""",
        input=selected_script,
    )
    return response.output_text.strip()


def generate_audio_bytes(client, voiceover, gender):
    settings = VOICE_SETTINGS[gender]
    response = client.audio.speech.create(
        model=TTS_MODEL,
        voice=settings["voice"],
        input=voiceover,
        instructions=settings["instructions"],
        response_format="mp3",
        speed=1.0,
    )
    return response.content


def main():
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="🎬",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.title("🎬 TikTok AI Agent")
    st.caption("Creative Director • Storytelling • Review sản phẩm • Voice Studio")
    st.markdown(
        "Tạo 3 kịch bản TikTok khác biệt, chọn bản yêu thích, "
        "biên tập lời thoại và xuất audio giọng nam/nữ."
    )

    with st.sidebar:
        st.subheader("⚙️ Cấu hình")
        model_name = st.text_input(
            "Model viết kịch bản",
            value=DEFAULT_MODEL,
            help="Mặc định lấy từ biến OPENAI_MODEL hoặc gpt-5.5.",
        )
        st.session_state["model_name"] = model_name.strip() or DEFAULT_MODEL
        st.caption(f"Model tạo giọng đọc: {TTS_MODEL}")
        st.divider()
        st.markdown("**Bảo mật API Key**")
        st.caption(
            "API Key được đọc từ Streamlit Secrets hoặc biến môi trường. "
            "Không nhập hoặc đăng API Key trong mã nguồn/GitHub."
        )

    client = get_client()
    if client is None:
        st.error("Chưa tìm thấy OpenAI API Key.")
        st.markdown(
            """
**Cách thêm API Key trên Streamlit Cloud:**
1. Mở ứng dụng sau khi deploy.
2. Vào **App settings → Secrets**.
3. Thêm nội dung sau (thay bằng API Key của bạn):

```toml
OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"
```

4. Lưu Secrets rồi khởi động lại ứng dụng.

Không gửi API Key vào khung chat và không đưa API Key lên GitHub.
"""
        )
        st.stop()

    with st.form("product_form"):
        st.subheader("1. Thông tin sản phẩm")
        product_info = st.text_area(
            "Mô tả sản phẩm",
            height=190,
            placeholder=(
                "Ví dụ: Máy in nhiệt mini, kích thước..., cách kết nối..., "
                "công dụng..., giá bán (nếu muốn đưa vào kịch bản)..."
            ),
        )
        col_a, col_b = st.columns(2)
        with col_a:
            duration = st.select_slider(
                "Thời lượng mỗi video",
                options=[15, 20, 25, 30],
                value=20,
                format_func=lambda x: f"{x} giây",
            )
        with col_b:
            st.write("")
            st.write("")
            st.caption("Mỗi lần tạo sẽ có 3 cách kể chuyện riêng biệt.")
        trend_reference = st.text_area(
            "Nguồn trend (không bắt buộc)",
            height=100,
            placeholder="Dán mô tả trend, âm thanh, hashtag hoặc đường dẫn bạn muốn tham khảo...",
        )
        submitted = st.form_submit_button(
            "✨ TẠO 3 KỊCH BẢN",
            type="primary",
            use_container_width=True,
        )

    if submitted:
        if not product_info.strip():
            st.warning("Bạn hãy nhập thông tin sản phẩm trước nhé.")
        else:
            try:
                with st.spinner("AI đang phân tích sản phẩm và sáng tạo 3 kịch bản..."):
                    generated = create_tiktok_script(
                        client, product_info, duration, trend_reference
                    )
                st.session_state["generated_script"] = generated
                st.session_state["product_info"] = product_info
                st.session_state["selected_version"] = "Phiên bản 1 – Hài hước"
                st.session_state.pop("voiceover", None)
                st.session_state.pop("audio_files", None)
                st.success("Đã tạo xong 3 phiên bản kịch bản!")
            except Exception as exc:
                st.error(f"Không tạo được kịch bản: {exc}")

    script = st.session_state.get("generated_script")
    if script:
        st.divider()
        st.subheader("2. Kết quả sáng tạo")
        st.download_button(
            "⬇️ Tải toàn bộ 3 kịch bản (.txt)",
            data=script.encode("utf-8"),
            file_name="tiktok_ai_agent_scripts.txt",
            mime="text/plain",
            use_container_width=True,
        )

        versions = [
            ("Phiên bản 1 – Hài hước", 1),
            ("Phiên bản 2 – Bất ngờ / Twist", 2),
            ("Phiên bản 3 – Review tự nhiên", 3),
        ]
        tabs = st.tabs([v[0] for v in versions])
        for tab, (label, number) in zip(tabs, versions):
            with tab:
                try:
                    version_text = extract_version(script, number)
                    st.markdown(version_text)
                    st.download_button(
                        f"⬇️ Tải {label}",
                        data=version_text.encode("utf-8"),
                        file_name=f"tiktok_script_version_{number}.txt",
                        mime="text/plain",
                        key=f"download_version_{number}",
                    )
                except ValueError as exc:
                    st.warning(str(exc))

        st.divider()
        st.subheader("3. Voice Studio – Tạo giọng đọc")
        version_labels = {
            "Phiên bản 1 – Hài hước": 1,
            "Phiên bản 2 – Bất ngờ / Twist": 2,
            "Phiên bản 3 – Review tự nhiên": 3,
        }
        selected_label = st.radio(
            "Chọn kịch bản muốn chuyển thành audio",
            list(version_labels.keys()),
            horizontal=False,
            key="selected_version",
        )
        selected_number = version_labels[selected_label]
        try:
            selected_script = extract_version(script, selected_number)
        except ValueError as exc:
            st.error(str(exc))
            selected_script = ""

        if st.button("📝 Biên tập lời thoại", use_container_width=True):
            try:
                with st.spinner("AI đang tách lời thoại khỏi mô tả cảnh..."):
                    voiceover = extract_voiceover(client, selected_script)
                st.session_state["voiceover"] = voiceover
                st.session_state.pop("audio_files", None)
            except Exception as exc:
                st.error(f"Không biên tập được lời thoại: {exc}")

        voiceover = st.session_state.get("voiceover")
        if voiceover:
            st.text_area(
                "Lời thoại dùng để tạo audio (có thể chỉnh sửa)",
                value=voiceover,
                height=180,
                key="editable_voiceover",
            )
            if st.button("🎙️ TẠO AUDIO GIỌNG NAM VÀ NỮ", type="primary", use_container_width=True):
                final_voiceover = st.session_state.get("editable_voiceover", voiceover).strip()
                if not final_voiceover:
                    st.warning("Lời thoại đang trống.")
                else:
                    audio_results = {}
                    try:
                        progress = st.progress(0)
                        for idx, gender in enumerate(["Nam", "Nữ"], start=1):
                            with st.spinner(f"Đang tạo audio giọng {gender.lower()}..."):
                                audio_results[gender] = generate_audio_bytes(
                                    client, final_voiceover, gender
                                )
                            progress.progress(idx / 2)
                        st.session_state["audio_files"] = audio_results
                        st.session_state["final_voiceover"] = final_voiceover
                        st.success("Đã tạo xong audio giọng nam và nữ!")
                    except Exception as exc:
                        st.error(f"Không tạo được audio: {exc}")

        audio_files = st.session_state.get("audio_files", {})
        if audio_files:
            st.subheader("4. Nghe thử và tải audio")
            cols = st.columns(2)
            for col, gender in zip(cols, ["Nam", "Nữ"]):
                with col:
                    st.markdown(f"**Giọng {gender}**")
                    st.audio(audio_files[gender], format="audio/mp3")
                    st.download_button(
                        f"⬇️ Tải MP3 giọng {gender.lower()}",
                        data=audio_files[gender],
                        file_name=f"tiktok_review_{gender.lower()}.mp3",
                        mime="audio/mpeg",
                        key=f"download_audio_{gender}",
                        use_container_width=True,
                    )
            st.download_button(
                "⬇️ Tải lời thoại (.txt)",
                data=st.session_state.get("final_voiceover", "").encode("utf-8"),
                file_name="tiktok_voiceover.txt",
                mime="text/plain",
                use_container_width=True,
            )

    st.divider()
    st.caption(
        "Lưu ý: AI hỗ trợ sáng tạo dựa trên dữ liệu bạn nhập. "
        "Hãy kiểm tra lại giá, thông số, công dụng và nội dung quảng cáo trước khi đăng."
    )


if __name__ == "__main__":
    main()
