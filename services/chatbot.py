from __future__ import annotations

from typing import Dict, Any


def _rates_text(rates_payload: Dict[str, Any]) -> str:
    lines = []
    for item in rates_payload.get("rates", []):
        lines.append(f"- {item['pair']}: {item['rate']} VND ({item['change']})")
    return "\n".join(lines)


def _find_rate(rates_payload: Dict[str, Any], pair_prefix: str) -> str:
    for item in rates_payload.get("rates", []):
        if item["pair"].startswith(pair_prefix):
            return f"{item['pair']} hiện khoảng {item['rate']} VND"
    return ""


def build_bot_reply(message: str, rates_payload: Dict[str, Any]) -> str:
    msg = message.lower()

    if any(k in msg for k in ["tỷ giá", "ty gia", "usd", "jpy", "krw", "cny", "eur", "yên", "yen", "won"]):
        return (
            "Mình đang theo dõi các tỷ giá chính của NomadFi:\n"
            f"{_rates_text(rates_payload)}\n\n"
            "Gợi ý: nếu bạn chuẩn bị chuyển tiền, du học hoặc mua hàng quốc tế, nên bật cảnh báo tỷ giá và chia nhỏ giao dịch để giảm rủi ro biến động."
        )

    if any(k in msg for k in ["nhật", "japan", "du học nhật", "yên"]):
        jpy = _find_rate(rates_payload, "JPY")
        return (
            f"{jpy}.\n\n"
            "Nếu bạn chuẩn bị đi Nhật, NomadFi nên hỗ trợ 3 việc: lập ngân sách sinh hoạt theo tháng, bật cảnh báo JPY/VND trước thời điểm chuyển tiền, và chia nhỏ khoản đổi tiền thay vì đổi một lần. "
            "Trong bản demo, bạn có thể dùng mục Travel Planner để ước tính chi phí nhà ở, ăn uống, đi lại và học tập."
        )

    if any(k in msg for k in ["hàn", "korea", "krw", "won"]):
        krw = _find_rate(rates_payload, "KRW")
        return (
            f"{krw}.\n\n"
            "Nếu bạn chuẩn bị đi Hàn Quốc, nên theo dõi KRW/VND trước ít nhất 30–60 ngày. "
            "NomadFi có thể gợi ý ngân sách theo tháng và cảnh báo khi tỷ giá thay đổi mạnh."
        )

    if any(k in msg for k in ["đổi tiền", "doi tien", "chuyển tiền", "chuyen tien", "nên đổi", "nen doi"]):
        return (
            "Mình không khuyến nghị đầu tư hay cam kết tỷ giá tốt nhất, nhưng có thể tư vấn cách quản lý rủi ro:\n"
            "1. Không đổi toàn bộ tiền trong một lần nếu thời gian còn dài.\n"
            "2. Chia khoản đổi tiền thành nhiều phần nhỏ.\n"
            "3. Bật cảnh báo khi tỷ giá chạm mức mong muốn.\n"
            "4. Ưu tiên kênh ngân hàng hoặc ví điện tử được cấp phép, tránh giao dịch tự phát."
        )

    if any(k in msg for k in ["giả lập", "fx", "simulator", "giao dịch", "hoc", "học"]):
        return (
            "FX Simulator của NomadFi là khu vực học thực chiến không dùng tiền thật. "
            "Người dùng có tài khoản demo, thực hiện lệnh mua/bán giả lập, hoàn thành nhiệm vụ học tập và leo bảng xếp hạng. "
            "Tính năng này phù hợp với sinh viên tài chính, ngân hàng và người mới học ngoại hối."
        )

    if any(k in msg for k in ["ddp", "mua hàng", "mua sam", "mua sắm", "ship", "thuế", "hải quan", "hai quan"]):
        return (
            "Culture Market DDP của NomadFi là khu vực mua sắm sản phẩm văn hóa quốc tế minh bạch chi phí. "
            "Mỗi sản phẩm nên hiển thị: giá gốc ngoại tệ, giá quy đổi VND, phí vận chuyển, thuế/hải quan và tổng thanh toán cuối cùng. "
            "DDP giúp người dùng giảm lo ngại về phí ẩn khi mua hàng xuyên biên giới."
        )

    if any(k in msg for k in ["premium", "gói", "goi", "phí", "phi", "giá", "gia"]):
        return (
            "Gợi ý mô hình gói dịch vụ của NomadFi:\n"
            "- Basic: miễn phí, dành cho sinh viên và người mới bắt đầu.\n"
            "- Premium: 99.000 VNĐ/tháng, mở cảnh báo tỷ giá AI, quản lý dòng tiền đa ngoại tệ và báo cáo cá nhân.\n"
            "- B2B Education: dành cho trường đại học/CLB tài chính dùng FX Simulator để đào tạo."
        )

    if any(k in msg for k in ["rủi ro", "rui ro", "pháp lý", "phap ly", "an toàn", "bao mat", "bảo mật"]):
        return (
            "Với NomadFi, phần rủi ro cần nhấn mạnh là: pháp lý ngoại hối, bảo mật dữ liệu cá nhân, sai lệch tỷ giá, rủi ro đối tác logistics và rủi ro người dùng hiểu nhầm khuyến nghị AI là cam kết lợi nhuận. "
            "Cách xử lý là ghi rõ đây là công cụ hỗ trợ ra quyết định, không phải sàn giao dịch tiền thật; đồng thời liên kết ngân hàng, ví điện tử và logistics chính thống."
        )

    return (
        "Mình là chatbot tư vấn demo của NomadFi. Bạn có thể hỏi mình về tỷ giá USD/JPY/KRW/CNY, kế hoạch du học – du lịch, đổi tiền, FX Simulator, gói Premium hoặc mua sắm DDP. "
        "Ví dụ: 'Tỷ giá JPY hiện tại?', 'Tôi chuẩn bị đi Nhật 6 tháng thì cần lưu ý gì?', hoặc 'DDP là gì?'."
    )
