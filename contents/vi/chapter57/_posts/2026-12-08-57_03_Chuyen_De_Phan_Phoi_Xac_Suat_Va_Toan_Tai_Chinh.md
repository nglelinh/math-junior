---
layout: post
title: "Chuyên đề: Biến ngẫu nhiên rời rạc, phân phối nhị thức và Toán tài chính"
chapter: '57'
order: 3
lang: vi
categories:
- chapter57
lesson_type: optional
excerpt: "Chuyên đề tự chọn GDPT 2018 lớp 12: kì vọng, phương sai của biến ngẫu nhiên rời rạc, phân phối nhị thức B(n; p) và ứng dụng tiền tệ - đầu tư."
---

Đây là bài **Chuyên đề học tập tự chọn** (CT GDPT 2018 lớp 12), kết nối xác suất với bài toán ra quyết định trong tài chính, bảo hiểm và kiểm định chất lượng thông qua **biến ngẫu nhiên rời rạc**, **phân phối nhị thức** và các công thức **lãi kép – giá trị hiện tại**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau chuyên đề này, học sinh có thể:

- lập bảng phân phối xác suất, tính **kì vọng** $E(X)$, **phương sai** $V(X)$ và **độ lệch chuẩn** $\sigma(X)$ của biến ngẫu nhiên rời rạc;
- nhận dạng dãy phép thử Bernoulli và tính xác suất theo **phân phối nhị thức** $X \sim B(n; p)$;
- vận dụng công thức **lãi kép định kì**, **lãi kép liên tục** và **giá trị hiện tại (PV)** để so sánh các phương án đầu tư, tiết kiệm.

</div>

## Bài toán mở đầu

Một công ty bảo hiểm bán gói bảo hiểm tai nạn xe máy với mức phí $300\text{ nghìn đồng/năm}$. Nếu khách hàng an toàn cả năm, công ty lời trọn $300\text{ nghìn đồng}$; nhưng nếu khách hàng gặp tai nạn phải bồi thường $10\text{ triệu đồng}$, công ty lỗ nặng trên hợp đồng đó! Liệu công ty bảo hiểm có đang "đánh bạc" đầy may rủi, hay họ đã tính toán sẵn mức lợi nhuận trung bình chắc chắn cho hàng trăm nghìn hợp đồng?

Và ở góc độ cá nhân, nếu ai đó hứa trả cho bạn $200\text{ triệu đồng}$ sau $3$ năm nữa, món tiền đó tương đương với bao nhiêu tiền mặt ngay hôm nay nếu lãi suất ngân hàng là $8\%/\text{năm}$?

**Câu hỏi:** Kì vọng, phương sai đo lường lợi nhuận trung bình và rủi ro như thế nào, và dòng tiền theo thời gian được quy đổi qua lãi kép ra sao?

## Trực giác và Khám phá

Trong cuộc sống đầy bất định, một con số ngẫu nhiên như lợi nhuận kinh doanh hay số sản phẩm lỗi trong lô hàng không thể đoán trước chính xác từng lần, nhưng khi lặp lại nhiều lần, nó luôn tụ về quanh một giá trị trung bình dài hạn — gọi là **kì vọng $E(X)$**.

Tuy nhiên, chỉ nhìn kì vọng $E(X)$ thôi là chưa đủ! Hai phương án đầu tư có thể cùng cho lợi nhuận trung bình $100\text{ triệu/năm}$, nhưng một phương án luôn dao động nhẹ từ $90$ đến $110\text{ triệu}$, còn phương án kia lúc lời $500\text{ triệu}$, lúc lỗ $300\text{ triệu}$! Để đo độ "trồi sụt" (rủi ro) quanh mức trung bình đó, ta dùng **phương sai $V(X)$** và **độ lệch chuẩn $\sigma(X) = \sqrt{V(X)}$**: $\sigma(X)$ càng lớn thì rủi ro càng cao.

Còn đối với **phân phối nhị thức $B(n; p)$**: khi bạn lặp đi lặp lại $n$ lần một phép thử độc lập chỉ có hai kết quả "Thành công" (xác suất $p$) hoặc "Thất bại" (xác suất $1 - p$), xác suất có đúng $k$ lần thành công là $C_n^k p^k (1 - p)^{n - k}$ — trong đó $C_n^k$ đếm số cách chọn vị trí cho $k$ lần thành công đó!

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5703-distributions-finance.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5703-distributions-finance.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Kì vọng, phương sai và độ lệch chuẩn).** Cho biến ngẫu nhiên rời rạc $X$ nhận các giá trị $x_1, x_2, \dots, x_k$ với xác suất tương ứng $p_1, p_2, \dots, p_k$ ($\sum_{i=1}^k p_i = 1$).

- **Kì vọng (giá trị trung bình kì vọng):**
  $$E(X) = \sum_{i=1}^k x_i p_i.$$
- **Phương sai và độ lệch chuẩn:**
  $$V(X) = \sum_{i=1}^k (x_i - E(X))^2 p_i = \left(\sum_{i=1}^k x_i^2 p_i\right) - [E(X)]^2, \qquad \sigma(X) = \sqrt{V(X)}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Phân phối nhị thức $X \sim B(n; p)$).** Thực hiện $n$ phép thử Bernoulli độc lập với xác suất thành công mỗi lần là $p \in (0; 1)$. Gọi $X$ là số lần thành công trong $n$ phép thử đó. Với mọi $k \in \{0, 1, \dots, n\}$:

$$P(X = k) = C_n^k p^k (1 - p)^{n - k}.$$

Khi đó, kì vọng và phương sai của $X$ là:

$$E(X) = np, \qquad V(X) = np(1 - p).$$
</div>

<div class="textbook-statement" markdown="1">
**Các công thức Toán tài chính:** Với vốn gốc $A_0$, lãi suất $r$/kì hạn:

- **Lãi kép định kì sau $n$ kì hạn:** $A_n = A_0(1 + r)^n$.
- **Lãi kép liên tục sau thời gian $t$ năm (lãi suất danh nghĩa năm $r$):** $A(t) = A_0 e^{rt}$.
- **Giá trị hiện tại (PV)** của khoản tiền tương lai $F$ nhận được sau $n$ kì hạn: $PV = \dfrac{F}{(1 + r)^n}$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Ba lỗi sai hay gặp trong chuyên đề này!**

1. **Quên trừ phí/vốn ban đầu khi tính lợi nhuận ròng:** Trong bài toán bảo hiểm (Ví dụ 1), nếu bồi thường $2000\text{ nghìn đồng}$ thì lợi nhuận thực của công ty là $300 - 2000 = -1700$, **không phải** $-2000$!
2. **Dùng nhầm công thức $V(X)$ khi có số âm:** Nhớ công thức tính nhanh $V(X) = E(X^2) - [E(X)]^2$ (trung bình bình phương trừ bình phương trung bình), luôn kiểm tra kết quả $V(X) \ge 0$!
3. **Không đồng bộ đơn vị $r$ và $n$ trong lãi kép:** Nếu lãi suất tính theo **năm** nhưng ghép lãi theo **quý** ($4$ quý/năm), phải chia $r$ cho $4$ và nhân số năm lên $4$ lần trước khi bấm $A_0(1+r)^n$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Kì vọng lợi nhuận bảo hiểm).** Một công ty bảo hiểm bán hợp đồng bảo hiểm tai nạn xe máy giá $300\text{ nghìn đồng/năm}$. Giả sử xác suất khách hàng gặp sự cố phải bồi thường $10\text{ triệu đồng}$ là $0{,}015$, và bồi thường $2\text{ triệu đồng}$ là $0{,}04$; các trường hợp còn lại không phải bồi thường. Tính lợi nhuận kì vọng của công ty trên mỗi hợp đồng.

**Lời giải.**
Gọi $X$ (đơn vị: nghìn đồng) là lợi nhuận thu được trên $1$ hợp đồng:
- Không sự cố (xác suất $1 - 0{,}015 - 0{,}04 = 0{,}945$): $X = 300$.
- Sự cố mức $2\text{ triệu}$ (xác suất $0{,}04$): $X = 300 - 2000 = -1700$.
- Sự cố mức $10\text{ triệu}$ (xác suất $0{,}015$): $X = 300 - 10000 = -9700$.

Kì vọng lợi nhuận trên mỗi hợp đồng:
$$E(X) = 300\cdot 0{,}945 + (-1700)\cdot 0{,}04 + (-9700)\cdot 0{,}015 = 283{,}5 - 68 - 145{,}5 = 70\text{ (nghìn đồng)}.$$
*(Nhận xét: Dù có rủi ro bồi thường lớn, tính trung bình trên hàng vạn hợp đồng, công ty vẫn lãi đều đặn $70\text{ nghìn đồng/hợp đồng}$.)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phân phối nhị thức).** Một xạ thủ có xác suất bắn trúng bia ở mỗi phát là $0{,}8$. Xạ thủ bắn độc lập $4$ phát. Tính xác suất để xạ thủ bắn trúng:
1. Đúng $3$ phát;
2. Ít nhất $3$ phát.

**Lời giải.**
Gọi $X$ là số phát bắn trúng trong $4$ phát, khi đó $X \sim B(4; 0{,}8)$.
1. Xác suất bắn trúng đúng $3$ phát:
   $$P(X = 3) = C_4^3 (0{,}8)^3 (0{,}2)^1 = 4 \cdot 0{,}512 \cdot 0{,}2 = 0{,}4096.$$
2. Xác suất bắn trúng ít nhất $3$ phát ($X \in \{3, 4\}$):
   $$P(X \ge 3) = P(X = 3) + P(X = 4) = 0{,}4096 + C_4^4 (0{,}8)^4 (0{,}2)^0 = 0{,}4096 + 0{,}4096 = 0{,}8192.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (So sánh lãi kép định kì và lãi kép liên tục).** Gửi tiết kiệm $100\text{ triệu đồng}$ với lãi suất $6\%/\text{năm}$ trong $5$ năm. Tính tổng số tiền nhận được sau $5$ năm theo hai hình thức:
1. Lãi kép định kì hằng năm;
2. Lãi kép liên tục.

**Lời giải.**
Ta có $A_0 = 100$, $r = 0{,}06$, $n = t = 5$.
1. Lãi kép định kì hằng năm:
   $$A_5 = 100(1 + 0{,}06)^5 = 100 \cdot 1{,}06^5 \approx 133{,}82\text{ (triệu đồng)}.$$
2. Lãi kép liên tục:
   $$A(5) = 100 \cdot e^{0{,}06 \cdot 5} = 100 \cdot e^{0{,}3} \approx 134{,}99\text{ (triệu đồng)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giá trị hiện tại của dòng tiền — Bài toán mở đầu).** Bạn được lựa chọn giữa hai phương án: nhận ngay $165\text{ triệu đồng}$ hôm nay, hoặc nhận $200\text{ triệu đồng}$ sau đúng $3$ năm nữa. Biết lãi suất ngân hàng ổn định ở mức $8\%/\text{năm}$ (lãi kép hằng năm). Phương án nào có lợi hơn về mặt tài chính?

**Lời giải.**
Quy đổi số tiền $200\text{ triệu đồng}$ ở tương lai ($3$ năm sau) về giá trị hiện tại ($PV$) ngày hôm nay:
$$PV = \frac{F}{(1 + r)^n} = \frac{200}{(1 + 0{,}08)^3} = \frac{200}{1{,}259712} \approx 158{,}77\text{ (triệu đồng)}.$$
Vì $165\text{ triệu} > 158{,}77\text{ triệu}$, nên **nhận ngay $165\text{ triệu đồng}$ hôm nay có lợi hơn** (nếu đem $165\text{ triệu}$ gửi ngân hàng $8\%/\text{năm}$ trong $3$ năm, bạn sẽ thu về $165 \cdot 1{,}08^3 \approx 207{,}85\text{ triệu} > 200\text{ triệu}$).
</div>

## Ứng dụng

- **Định giá bảo hiểm và quản trị rủi ro:** Công thức $E(X)$ và $\sigma(X)$ là phần chính của ngành định phí bảo hiểm (*Actuarial Science*), giúp tính mức phí sao cho doanh nghiệp có lãi kì vọng dương trong khi dự phòng đủ vốn cho độ lệch chuẩn bồi thường.
- **Kiểm định chất lượng sản xuất bằng lấy mẫu:** Thay vì kiểm tra $100\%$ sản phẩm gây tốn kém, nhà máy lấy mẫu ngẫu nhiên $n$ sản phẩm và dùng phân phối nhị thức $B(n; p)$ để ước lượng tỉ lệ lỗi của cả lô hàng.
- **Tài chính cá nhân và thẩm định dự án (NPV):** Khái niệm Giá trị hiện tại ($PV$) giúp cá nhân và doanh nghiệp so sánh công bằng giữa các khoản tiền ở những thời điểm khác nhau (trả góp $0\%$ so với trả thẳng được chiết khấu, chọn gói lương hưu hay đầu tư bất động sản).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa phân phối nhị thức B(200; 0,15) và bảng phân phối rời rạc]({{ site.baseurl }}/public/images/chapter57/ex_57_03_binomial_dist.svg)

Cho biến ngẫu nhiên rời rạc $X \sim B(200; 0{,}15)$. Tính kì vọng $E(X)$, phương sai $V(X)$ và độ lệch chuẩn $\sigma(X)$ (làm tròn đến hàng phần trăm).

<details markdown="1">
<summary>Đáp án</summary>

- $E(X) = np = 200 \cdot 0{,}15 = 30$.
- $V(X) = np(1 - p) = 200 \cdot 0{,}15 \cdot 0{,}85 = 25{,}5$.
- $\sigma(X) = \sqrt{25{,}5} \approx 5{,}05$.

</details>

### Bậc 2: Hiểu khái niệm

Một biến ngẫu nhiên $X$ có bảng phân phối xác suất như sau (với $a$ là tham số):

| $X$ | $-1$ | $2$ | $5$ |
| :--- | :--- | :--- | :--- |
| $P$ | $0{,}2$ | $a$ | $0{,}3$ |

Tìm giá trị $a$ và tính kì vọng $E(X)$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì tổng các xác suất trong bảng phân phối phải bằng $1$: $0{,}2 + a + 0{,}3 = 1 \implies a = 0{,}5$.
- Kì vọng: $E(X) = (-1)\cdot 0{,}2 + 2 \cdot 0{,}5 + 5 \cdot 0{,}3 = -0{,}2 + 1{,}0 + 1{,}5 = 2{,}3$.

</details>

### Bậc 3: Phân tích và Chứng minh

Một đề thi trắc nghiệm có $10$ câu hỏi, mỗi câu có $4$ phương án lựa chọn (trong đó chỉ có $1$ phương án đúng). Một thí sinh không học bài nên chọn ngẫu nhiên hoàn toàn cả $10$ câu. Gọi $X$ là số câu trả lời đúng của thí sinh.
1. Tính số câu đúng kì vọng $E(X)$.
2. Tính xác suất để thí sinh đó trả lời đúng **ít nhất $1$ câu** (làm tròn đến hàng phần nghìn).

<details markdown="1">
<summary>Đáp án</summary>

Mỗi câu là một phép thử Bernoulli với xác suất đúng $p = \dfrac{1}{4} = 0{,}25$, nên $X \sim B(10; 0{,}25)$.
1. Số câu đúng kì vọng: $E(X) = 10 \cdot 0{,}25 = 2{,}5$ câu.
2. Dùng biến cố đối: xác suất không đúng câu nào là $P(X = 0) = C_{10}^0 (0{,}25)^0 (0{,}75)^{10} = 0{,}75^{10} \approx 0{,}0563$.
   Vậy xác suất đúng ít nhất $1$ câu: $P(X \ge 1) = 1 - 0{,}75^{10} \approx 0{,}944$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Hai cổ phiếu $A$ và $B$ có phân phối lợi nhuận (đơn vị: %) trong một năm như sau:
- Cổ phiếu $A$: lãi $10\%$ (xác suất $0{,}5$), lãi $14\%$ (xác suất $0{,}5$).
- Cổ phiếu $B$: lỗ $10\%$ (xác suất $0{,}5$), lãi $34\%$ (xác suất $0{,}5$).

Hãy tính kì vọng $E$ và độ lệch chuẩn $\sigma$ của cả hai cổ phiếu, rồi cho biết nhà đầu tư **ưa an toàn** và nhà đầu tư **ưa mạo hiểm** sẽ chọn cổ phiếu nào?

<details markdown="1">
<summary>Đáp án</summary>

- **Cổ phiếu $A$:** $E(A) = 10\cdot 0{,}5 + 14\cdot 0{,}5 = 12\%$.
  $V(A) = (10-12)^2\cdot 0{,}5 + (14-12)^2\cdot 0{,}5 = 4 \implies \sigma(A) = 2\%$.
- **Cổ phiếu $B$:** $E(B) = (-10)\cdot 0{,}5 + 34\cdot 0{,}5 = 12\%$.
  $V(B) = (-10-12)^2\cdot 0{,}5 + (34-12)^2\cdot 0{,}5 = 484 \implies \sigma(B) = 22\%$.
- **Kết luận:** Cả hai có cùng kì vọng $12\%$, nhưng cổ phiếu $A$ có độ lệch chuẩn rất nhỏ ($2\%$) phù hợp với nhà đầu tư **ưa an toàn**; cổ phiếu $B$ dao động cực mạnh ($22\%$) thu hút người **ưa mạo hiểm** tìm kiếm mức lãi cao $34\%$.

</details>

### Bậc 5: Khám phá mở rộng

Quy tắc $72$ trong tài chính cá nhân phát biểu rằng: để tính nhanh số năm cần thiết giúp số tiền gửi tiết kiệm **tăng gấp đôi** theo lãi kép với lãi suất $R\%/\text{năm}$, bạn chỉ cần lấy $\dfrac{72}{R}$! Chẳng hạn với lãi suất $6\%/\text{năm}$, tiền sẽ gấp đôi sau khoảng $\dfrac{72}{6} = 12$ năm. Hãy dùng công thức lãi kép liên tục $A_0 e^{rt} = 2A_0$ (lấy $\ln 2 \approx 0{,}693$) để giải thích vì sao con số kì diệu đó lại xấp xỉ $70$–$72$!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $X \sim B(100; 0{,}2)$. Tính $E(X)$ và $V(X)$.

<details markdown="1">
<summary>Đáp án</summary>

$E(X) = 100\cdot 0{,}2 = 20$; $V(X) = 100\cdot 0{,}2\cdot 0{,}8 = 16$.

</details>

**Bài tập 2 (Thông hiểu).** Một cầu thủ ném rổ có xác suất ném trúng mỗi quả là $0{,}7$. Cầu thủ thực hiện $5$ cú ném độc lập. Tính xác suất ném trúng **đúng $4$ quả**.

<details markdown="1">
<summary>Đáp án</summary>

$X \sim B(5; 0{,}7)$.
$P(X = 4) = C_5^4 (0{,}7)^4 (0{,}3)^1 = 5\cdot 0{,}2401\cdot 0{,}3 = 0{,}36015$.

</details>

**Bài tập 3 (Vận dụng).** Một dự án khởi nghiệp mang lại lợi nhuận ròng $400\text{ triệu}$ với xác suất $0{,}6$ và lỗ $250\text{ triệu}$ với xác suất $0{,}4$. Tính kì vọng $E(X)$ và độ lệch chuẩn $\sigma(X)$ của lợi nhuận dự án.

<details markdown="1">
<summary>Đáp án</summary>

- $E(X) = 400\cdot 0{,}6 + (-250)\cdot 0{,}4 = 240 - 100 = 140\text{ (triệu)}$.
- $E(X^2) = 400^2\cdot 0{,}6 + (-250)^2\cdot 0{,}4 = 96000 + 25000 = 121000$.
- $V(X) = 121000 - 140^2 = 121000 - 19600 = 101400$.
- $\sigma(X) = \sqrt{101400} \approx 318{,}43\text{ (triệu)}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Biến ngẫu nhiên rời rạc:** $E(X) = \sum x_i p_i$; $V(X) = \sum x_i^2 p_i - [E(X)]^2$; $\sigma(X) = \sqrt{V(X)}$.
- **Phân phối nhị thức $X \sim B(n; p)$:** $P(X = k) = C_n^k p^k (1 - p)^{n - k}$, $E(X) = np$, $V(X) = np(1 - p)$.
- **Toán tài chính:** Lãi kép $A_n = A_0(1+r)^n$, lãi kép liên tục $A(t) = A_0 e^{rt}$, giá trị hiện tại $PV = \dfrac{F}{(1+r)^n}$.

</div>
