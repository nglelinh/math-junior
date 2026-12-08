---
layout: post
title: "Biến cố hợp, biến cố giao và biến cố độc lập"
chapter: '51'
order: 1
lang: vi
categories:
- chapter51
lesson_type: required
excerpt: "Định nghĩa biến cố hợp A ∪ B, biến cố giao AB, hai biến cố xung khắc và hai biến cố độc lập."
---

Một học sinh thi hai môn Toán và Tiếng Anh: gọi $A$ là biến cố *"Đỗ môn Toán"*, $B$ là biến cố *"Đỗ môn Tiếng Anh"*. Khi đó biến cố *"Đỗ ít nhất một môn"* chính là **biến cố hợp** $A \cup B$, còn *"Đỗ cả hai môn"* là **biến cố giao** $A \cap B$. Nếu kết quả thi môn Toán không ảnh hưởng gì tới xác suất đỗ Tiếng Anh, ta gọi $A$ và $B$ là hai **biến cố độc lập**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- biểu diễn **biến cố hợp ($A \cup B$)** và **biến cố giao ($AB$ hay $A \cap B$)** theo ngôn ngữ tập hợp;
- phân biệt hai **biến cố xung khắc** ($A \cap B = \varnothing$) và hai **biến cố độc lập** (xảy ra của biến cố này không làm thay đổi xác suất của biến cố kia).

</div>

## Biến cố hợp, giao, xung khắc và độc lập

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Các quan hệ biến cố).** Cho hai biến cố $A$ và $B$ trên cùng không gian mẫu $\Omega$:
- **Biến cố hợp ($A \cup B$):** xảy ra khi **ít nhất một** trong hai biến cố $A$ hoặc $B$ xảy ra.
- **Biến cố giao ($A \cap B$ hoặc $AB$):** xảy ra khi **cả hai** biến cố $A$ và $B$ cùng xảy ra.
- **Hai biến cố xung khắc:** $A$ và $B$ **không bao giờ đồng thời xảy ra** ($A \cap B = \varnothing$).
- **Hai biến cố độc lập:** việc xảy ra hay không xảy ra của $A$ **không ảnh hưởng** đến xác suất xảy ra của $B$ (và ngược lại).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Đừng nhầm lẫn Xung khắc và Độc lập!**
- **Xung khắc** nghĩa là chúng **loại trừ nhau** ($A$ xảy ra thì $B$ chắc chắn không xảy ra, ví dụ tung $1$ đồng xu ra Sấp và Ngửa).
- **Độc lập** nghĩa là chúng **không dính dáng nhau** (ví dụ tung đồng xu thứ nhất và đồng xu thứ hai). Hai biến cố có xác suất dương mà xung khắc thì **không thể** độc lập!
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Gieo một con xúc xắc cân đối. Gọi $A$: *"Ra số chấm chẵn"*, $B$: *"Ra số chấm chia hết cho $3$"*. Viết tập hợp biến cố hợp $A \cup B$ và biến cố giao $AB$.

<details>
<summary>Đáp án</summary>

$A = \{2; 4; 6\}$, $B = \{3; 6\}$.
$A \cup B = \{2; 3; 4; 6\}$; $\;AB = \{6\}$. Vì $AB \neq \varnothing$ nên $A$ và $B$ không xung khắc.

</details>

**Bài tập 2 (Thông hiểu).** Hai xạ thủ A và B mỗi người bắn một viên đạn độc lập vào bia. Gọi $X$: *"Người A bắn trúng"*, $Y$: *"Người B bắn trúng"*. Biểu diễn biến cố *"Có đúng $1$ người bắn trúng bia"* theo $X, Y, \overline{X}, \overline{Y}$.

<details>
<summary>Đáp án</summary>

Biến cố đó là $(X\overline{Y}) \cup (\overline{X}Y)$ ("A trúng, B trượt" hoặc "A trượt, B trúng").

</details>

**Bài tập 3 (Vận dụng).** Chọn ngẫu nhiên $1$ thẻ từ $10$ thẻ ghi số $1$ đến $10$. Gọi $A$: *"Số chia hết cho $2$"* và $B$: *"Số chia hết cho $5$"*. Kiểm tra xem $A$ và $B$ có độc lập không (dùng $P(AB) = P(A) \cdot P(B)$).

<details>
<summary>Đáp án</summary>

$A = \{2; 4; 6; 8; 10\} \implies P(A) = 0{,}5$.
$B = \{5; 10\} \implies P(B) = 0{,}2$.
$AB = \{10\} \implies P(AB) = 0{,}1$.
Vì $P(A) \cdot P(B) = 0{,}5 \cdot 0{,}2 = 0{,}1 = P(AB)$ nên $A$ và $B$ **độc lập**!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Hợp ($A \cup B$)** = "hoặc / ít nhất một"; **Giao ($AB$)** = "và / cả hai".
- **Xung khắc:** $A \cap B = \varnothing$; **Độc lập:** $P(AB) = P(A)P(B)$.
</div>
