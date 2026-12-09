---
layout: post
title: "Xác suất thực nghiệm"
chapter: '07'
order: 4
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Phép thử ngẫu nhiên, kết quả có thể, sự kiện và cách tính xác suất thực nghiệm qua thí nghiệm lặp đi lặp lại."
---

Khi tung một đồng xu cân đối, ta không thể đoán chắc lần tiếp theo sẽ ra mặt Sấp hay mặt Ngửa. Nhưng nếu kiên nhẫn tung $1\,000$ lần, một quy luật bất ngờ hiện ra: tỷ lệ lần xuất hiện mặt Ngửa luôn tiến sát về mức $0{,}5$ ($50\%$).

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- liệt kê tất cả các kết quả có thể của một phép thử đơn giản (tung đồng xu, gieo xúc xắc, rút thẻ);
- phân biệt sự kiện chắc chắn, không thể và có thể xảy ra;
- tính **xác suất thực nghiệm** của một sự kiện sau $n$ lần thử nghiệm lặp lại.

</div>

## Phép thử, kết quả có thể và sự kiện

Trong một trò chơi hoặc thí nghiệm ngẫu nhiên:
- Khi tung $1$ đồng xu, tập hợp các kết quả có thể là $\{\text{Sấp (S)}, \text{Ngửa (N)}\}$.
- Khi gieo $1$ con xúc xắc $6$ mặt cân đối, tập hợp các kết quả có thể là $\{1, 2, 3, 4, 5, 6\}$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Xác suất thực nghiệm).** Thực hiện lặp đi lặp lại một hoạt động (như tung đồng xu, gieo xúc xắc, lấy bóng) $n$ lần. Nếu sự kiện $E$ xảy ra $k$ lần ($0 \le k \le n$) thì **xác suất thực nghiệm** của sự kiện $E$ là tỉ số:

$$P_{\text{thực nghiệm}}(E) = \dfrac{k}{n}.$$
</div>

Khi số lần thử $n$ còn nhỏ (chẳng hạn $n = 10$), xác suất thực nghiệm có thể dao động mạnh ($0{,}3$ hoặc $0{,}7$). Khi $n$ càng lớn, xác suất thực nghiệm càng ổn định quanh một giá trị xác định (gọi là xác suất lí thuyết, sẽ học sâu hơn ở các lớp trên và khoá Xác suất Thống kê).

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Gieo một con xúc xắc $50$ lần, thấy mặt $6$ chấm xuất hiện $9$ lần, mặt có số chấm chẵn xuất hiện $26$ lần. Khi đó:

- Xác suất thực nghiệm xuất hiện mặt $6$ chấm là $\dfrac{9}{50} = 0{,}18 = 18\%$.
- Xác suất thực nghiệm xuất hiện mặt số chẵn là $\dfrac{26}{50} = 0{,}52 = 52\%$.
</div>

## Minh hoạ: Mô phỏng tung đồng xu và gieo xúc xắc

Hãy bấm tung $10$, $100$ hay $1\,000$ lần để quan sát đường biểu diễn xác suất thực nghiệm hội tụ về giá trị ổn định:

{% include interactive-frame.html path="interactives/chapter07/coin-dice-sim.html" title="Minh hoạ: Mô phỏng tung đồng xu và gieo xúc xắc" description="Chạy thử nghiệm nhiều lần để quan sát tần số tương đối và xác suất thực nghiệm." height="430px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Một hộp có $5$ quả bóng màu xanh và $3$ quả bóng màu đỏ giống nhau về kích thước. Lấy ngẫu nhiên $1$ quả bóng. Sự kiện nào dưới đây là chắc chắn, không thể, có thể?
a) Lấy được quả bóng màu vàng.
b) Lấy được quả bóng màu xanh.
c) Lấy được quả bóng màu xanh hoặc màu đỏ.

<details>
<summary>Đáp án</summary>

a) Không thể (trong hộp không có bóng vàng).
b) Có thể xảy ra.
c) Chắc chắn xảy ra (vì hộp chỉ có bóng xanh và bóng đỏ).

</details>

**Bài tập 2 (Thông hiểu).** Minh tung đồng xu $40$ lần thì có $17$ lần ra mặt Sấp. Tính xác suất thực nghiệm của sự kiện "xuất hiện mặt Ngửa".

<details>
<summary>Đáp án</summary>

Số lần xuất hiện mặt Ngửa là $40 - 17 = 23$ lần.
Xác suất thực nghiệm ra mặt Ngửa là $\dfrac{23}{40} = 0{,}575$ (tức $57{,}5\%$).

</details>

**Bài tập 3 (Vận dụng).** Một cầu thủ bóng rổ thực hiện $80$ cú ném phạt và ghi điểm $64$ lần. Nếu giữ nguyên phong độ đó, dự đoán trong $25$ cú ném phạt tiếp theo cầu thủ đó sẽ ghi điểm khoảng bao nhiêu lần?

<details>
<summary>Đáp án</summary>

Xác suất thực nghiệm ném trúng rổ là $\dfrac{64}{80} = 0{,}8 = 80\%$.
Số lần ghi điểm dự kiến trong $25$ cú ném tiếp theo: $25 \cdot 0{,}8 = 20$ lần.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Xác suất thực nghiệm của sự kiện $E$ bằng $\dfrac{k}{n}$ (số lần xảy ra chia cho tổng số lần thử), luôn nằm từ $0$ đến $1$.
- Số lần thử $n$ càng lớn thì xác suất thực nghiệm càng ổn định.
</div>
