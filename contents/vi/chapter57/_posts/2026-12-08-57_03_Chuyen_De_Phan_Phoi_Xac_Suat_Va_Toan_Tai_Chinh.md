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

Đây là bài **Chuyên đề học tập tự chọn** (CT GDPT 2018 lớp 12), kết nối xác suất với bài toán ra quyết định tài chính, bảo hiểm và kiểm định chất lượng bằng **biến ngẫu nhiên rời rạc** và **phân phối nhị thức**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau chuyên đề này, học sinh có thể:

- lập bảng phân phối xác suất, tính **kì vọng** $E(X)$, **phương sai** $V(X)$ và **độ lệch chuẩn** $\sigma(X)$ của biến ngẫu nhiên rời rạc;
- nhận dạng phép thử Bernoulli và tính xác suất theo **phân phối nhị thức** $X \sim B(n; p)$;
- vận dụng lãi kép, giá trị kì vọng và chi phí cơ hội trong các tình huống tài chính cá nhân.

</div>

## Biến ngẫu nhiên rời rạc và kì vọng, phương sai

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Kì vọng và phương sai).** Cho biến ngẫu nhiên rời rạc $X$ nhận các giá trị $x_1, x_2, \dots, x_k$ với xác suất tương ứng $p_1, p_2, \dots, p_k$ ($\sum_{i=1}^k p_i = 1$).
- **Kì vọng (giá trị trung bình kì vọng):**
  $$E(X) = \sum_{i=1}^k x_i p_i.$$
- **Phương sai và độ lệch chuẩn:**
  $$V(X) = \sum_{i=1}^k (x_i - E(X))^2 p_i = \left(\sum_{i=1}^k x_i^2 p_i\right) - [E(X)]^2, \qquad \sigma(X) = \sqrt{V(X)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một công ty bảo hiểm bán hợp đồng bảo hiểm tai nạn xe máy giá $300\text{ nghìn đồng/năm}$. Giả sử xác suất khách hàng gặp sự cố phải bồi thường $10\text{ triệu đồng}$ là $0{,}015$, và bồi thường $2\text{ triệu đồng}$ là $0{,}04$; các trường hợp còn lại không phải bồi thường. Tính lợi nhuận kì vọng của công ty trên mỗi hợp đồng.

**Lời giải.**
Gọi $X$ (đơn vị: nghìn đồng) là lợi nhuận thu được trên $1$ hợp đồng:
- Không sự cố (xác suất $1 - 0{,}015 - 0{,}04 = 0{,}945$): $X = 300$.
- Sự cố mức $2\text{ triệu}$ (xác suất $0{,}04$): $X = 300 - 2000 = -1700$.
- Sự cố mức $10\text{ triệu}$ (xác suất $0{,}015$): $X = 300 - 10000 = -9700$.

Kì vọng lợi nhuận:
$$E(X) = 300\cdot 0{,}945 + (-1700)\cdot 0{,}04 + (-9700)\cdot 0{,}015 = 283{,}5 - 68 - 145{,}5 = 70\text{ (nghìn đồng)}.$$
</div>

## Phân phối nhị thức $B(n; p)$

Thực hiện $n$ phép thử độc lập giống nhau, trong mỗi phép thử biến cố $A$ xảy ra với xác suất không đổi $p \in (0; 1)$ (gọi là **dãy phép thử Bernoulli**). Gọi $X$ là **số lần xảy ra biến cố $A$** trong $n$ phép thử đó.

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Phân phối nhị thức $X \sim B(n; p)$).** Với mọi $k \in \{0, 1, \dots, n\}$:
$$P(X = k) = C_n^k p^k (1 - p)^{n - k}.$$
Khi đó, kì vọng và phương sai có công thức cực gọn:
$$E(X) = np, \qquad V(X) = np(1 - p).$$
</div>

## Lãi kép liên tục và giá trị hiện tại

Trong Toán tài chính, nếu gửi số vốn gốc $A_0$ với lãi suất $r$/kì hạn:
- **Lãi kép theo $n$ kì hạn:** $A_n = A_0(1 + r)^n$.
- **Lãi kép liên tục** trong thời gian $t$ năm với lãi suất danh nghĩa năm $r$: $A(t) = A_0 e^{rt}$.
- **Giá trị hiện tại (PV)** của khoản tiền $F$ nhận được sau $n$ kì hạn: $PV = \frac{F}{(1 + r)^n}$.

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $X \sim B(100; 0{,}2)$. Tính $E(X)$ và $V(X)$.

<details>
<summary>Đáp án</summary>

$E(X) = 100\cdot 0{,}2 = 20$; $V(X) = 100\cdot 0{,}2\cdot 0{,}8 = 16$.

</details>

**Bài tập 2 (Thông hiểu).** Một cầu thủ ném rổ có xác suất ném trúng mỗi quả là $0{,}7$. Cầu thủ thực hiện $5$ cú ném độc lập. Tính xác suất ném trúng **đúng $4$ quả**.

<details>
<summary>Đáp án</summary>

$X \sim B(5; 0{,}7)$.
$P(X = 4) = C_5^4 (0{,}7)^4 (0{,}3)^1 = 5\cdot 0{,}2401\cdot 0{,}3 = 0{,}36015$.

</details>

**Bài tập 3 (Vận dụng).** Một dự án khởi nghiệp mang lại lợi nhuận ròng $400\text{ triệu}$ với xác suất $0{,}6$ và lỗ $250\text{ triệu}$ với xác suất $0{,}4$. Tính kì vọng $E(X)$ và độ lệch chuẩn $\sigma(X)$ của lợi nhuận dự án.

<details>
<summary>Đáp án</summary>

- $E(X) = 400\cdot 0{,}6 + (-250)\cdot 0{,}4 = 240 - 100 = 140\text{ (triệu)}$.
- $E(X^2) = 400^2\cdot 0{,}6 + (-250)^2\cdot 0{,}4 = 96000 + 25000 = 121000$.
- $V(X) = 121000 - 140^2 = 121000 - 19600 = 101400$.
- $\sigma(X) = \sqrt{101400} \approx 318{,}43\text{ (triệu)}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $E(X) = \sum x_i p_i$, $V(X) = \sum x_i^2 p_i - [E(X)]^2$.
- Nếu $X \sim B(n; p)$ thì $P(X = k) = C_n^k p^k (1-p)^{n-k}$, $E(X) = np$, $V(X) = np(1-p)$.
</div>
