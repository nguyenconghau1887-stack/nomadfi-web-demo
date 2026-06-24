async function refreshRates() {
  try {
    const res = await fetch("/api/rates?force=1");
    const data = await res.json();
    updateRatesUI(data);
  } catch (err) {
    appendMessage("bot", "Không thể gọi API nội bộ. Hãy kiểm tra Flask server trong PyCharm.");
  }
}

function updateRatesUI(data) {
  const heroRates = document.getElementById("heroRates");
  const rateTable = document.getElementById("rateTable");
  const status = document.getElementById("apiStatus");
  const apiKpi = document.getElementById("apiKpi");
  const sourceNote = document.getElementById("sourceNote");
  const rateNote = document.getElementById("rateNote");

  heroRates.innerHTML = data.rates.map(r => `
    <div class="rate-card">
      <small>${r.pair}</small>
      <strong>${r.rate}</strong>
      <span class="${r.status}">${r.change}</span>
    </div>
  `).join("");

  rateTable.innerHTML = data.rates.map(r => `
    <tr>
      <td><b>${r.pair}</b></td>
      <td>${r.rate}</td>
      <td class="${r.status}">${r.change}</td>
      <td>${r.status === "up" ? "Tăng" : r.status === "down" ? "Giảm" : "Ổn định"}</td>
    </tr>
  `).join("");

  status.innerText = data.ok ? "Live" : "Demo";
  status.className = data.ok ? "status" : "status demo";
  apiKpi.innerText = data.ok ? "Đang kết nối" : "Dữ liệu mẫu";
  sourceNote.innerText = `Nguồn: ${data.source} • Cập nhật: ${data.updated_at}`;
  rateNote.innerText = data.note;

  const jpy = data.rates.find(r => r.pair === "JPY/VND");
  document.getElementById("aiMessage").innerText =
    jpy ? `JPY/VND hiện khoảng ${jpy.rate}. Có thể dùng tỷ giá này để lập kế hoạch du học, du lịch hoặc chuyển tiền.` :
    "Đã cập nhật tỷ giá mới.";
}

function scrollToChat() {
  document.getElementById("chatbot").scrollIntoView({ behavior: "smooth" });
}

function appendMessage(type, text) {
  const box = document.getElementById("messages");
  const div = document.createElement("div");
  div.className = `msg ${type}`;
  div.innerText = text;
  box.appendChild(div);
  box.scrollTop = box.scrollHeight;
}

function quickAsk(text) {
  document.getElementById("chatInput").value = text;
  sendChat(new Event("submit"));
}

async function sendChat(event) {
  event.preventDefault();
  const input = document.getElementById("chatInput");
  const message = input.value.trim();
  if (!message) return;

  appendMessage("user", message);
  input.value = "";

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message })
    });
    const data = await res.json();
    appendMessage("bot", data.reply);
  } catch (err) {
    appendMessage("bot", "Chatbot đang gặp lỗi kết nối. Hãy kiểm tra Terminal trong PyCharm.");
  }
}

function formatVND(value) {
  return new Intl.NumberFormat("vi-VN").format(Math.round(value)) + " VNĐ";
}

function calculatePlan() {
  const country = document.getElementById("country").value;
  const months = Number(document.getElementById("months").value || 1);
  const budget = Number(document.getElementById("budget").value || 0);

  const data = {
    japan: { name:"Nhật Bản", house:7500000, food:5000000, transport:2000000, other:4166667, currency:"JPY" },
    korea: { name:"Hàn Quốc", house:6500000, food:4500000, transport:1800000, other:3500000, currency:"KRW" },
    singapore: { name:"Singapore", house:12000000, food:6500000, transport:2500000, other:5000000, currency:"SGD" },
  }[country];

  const costs = [
    ["Nhà ở", data.house * months],
    ["Ăn uống", data.food * months],
    ["Đi lại", data.transport * months],
    ["Học tập/khác", data.other * months],
  ];

  const total = costs.reduce((sum, item) => sum + item[1], 0);
  const gap = budget - total;

  document.getElementById("planTitle").innerText = `Dự toán ${months} tháng tại ${data.name}`;
  document.getElementById("planResult").innerHTML = costs.map(([name, value]) => `
    <div class="result-row"><span>${name}</span><b>${formatVND(value)}</b></div>
  `).join("");
  document.getElementById("totalCost").innerText = formatVND(total);
  document.getElementById("gapText").innerText = gap >= 0
    ? `Ngân sách hiện có đang dư khoảng ${formatVND(gap)}. Có thể thiết lập cảnh báo tỷ giá ${data.currency}/VND.`
    : `Ngân sách hiện có còn thiếu khoảng ${formatVND(Math.abs(gap))}. Gợi ý: chia nhỏ kế hoạch tiết kiệm và bật cảnh báo tỷ giá ${data.currency}/VND.`;
}

let profit = 3.8;
function simulateTrade(type) {
  const delta = type === "buy" ? 0.6 : -0.4;
  profit = Math.max(-5, Math.min(15, profit + delta + (Math.random() - 0.5) * 0.9));
  document.getElementById("demoProfit").innerText =
    (profit >= 0 ? "+" : "") + profit.toFixed(1).replace(".", ",") + "%";
}

calculatePlan();
setInterval(refreshRates, 5 * 60 * 1000);
