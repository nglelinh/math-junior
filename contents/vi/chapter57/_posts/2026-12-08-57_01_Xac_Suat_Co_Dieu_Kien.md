---
layout: post
title: "Xác suất có điều kiện"
chapter: '57'
order: 1
lang: vi
categories:
- chapter57
lesson_type: required
excerpt: "Định nghĩa xác suất có điều kiện P(A|B), sơ đồ cây và quy tắc nhân xác suất cho hai biến cố phụ thuộc."
---

Khi biết trước một thông tin mới — chẳng hạn *"trời đã kéo mây đen"* hoặc *"người đó đã xét nghiệm dương tính"* — không gian mẫu thu hẹp lại và xác suất xảy ra biến cố $A$ cũng thay đổi theo. Đó chính là **xác suất có điều kiện** $P(A \mid B)$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- hiểu và tính được **xác suất có điều kiện** $P(A \mid B)$ theo định nghĩa và bằng **sơ đồ cây**;
- vận dụng **công thức nhân xác suất**: $P(AB) = P(B)\cdot P(A \mid B)$;
- nhận biết hai biến cố độc lập qua điều kiện $P(A \mid B) = P(A)$.

</div>

## Định nghĩa xác suất có điều kiện

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Xác suất có điều kiện).** Cho hai biến cố $A$ và $B$ với $P(B) > 0$. **Xác suất của biến cố $A$ với điều kiện biến cố $B$ đã xảy ra**, kí hiệu là $P(A \mid B)$, được xác định bởi:
$$P(A \mid B) = \frac{P(AB)}{P(B)}.$$
Khi tất cả các kết quả đồng khả năng, ta còn có: $P(A \mid B) = \frac{n(AB)}{n(B)}$.
</div>

Từ định nghĩa trên, suy ra ngay **công thức nhân xác suất**:
$$P(AB) = P(B)\cdot P(A \mid B) = P(A)\cdot P(B \mid A).$$

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một hộp có $6$ bi xanh và $4$ bi đỏ. Rút ngẫu nhiên lần lượt $2$ bi **không hoàn lại**. Tính xác suất để cả $2$ bi đều màu xanh.

**Lời giải.**
Gọi $A$: "bi thứ nhất xanh", $B$: "bi thứ hai xanh".
- Xác suất bi thứ nhất xanh: $P(A) = \frac{6}{10} = \frac{3}{5}$.
- Khi $A$ đã xảy ra, trong hộp còn $5$ bi xanh và $4$ bi đỏ ($9$ bi), nên $P(B \mid A) = \frac{5}{9}$.
- Vậy $P(AB) = P(A)\cdot P(B \mid A) = \frac{3}{5}\cdot \frac{5}{9} = \frac{1}{3}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Trong một lớp học gồm $40$ học sinh có $25$ bạn thích Toán, $20$ bạn thích Lí và $10$ bạn thích cả hai môn. Chọn ngẫu nhiên một học sinh. Biết bạn đó thích Toán, tính xác suất để bạn đó cũng thích Lí.

**Lời giải.**
Gọi $T$: "thích Toán", $L$: "thích Lí". Ta có $n(T) = 25$ và $n(LT) = 10$.
$$P(L \mid T) = \frac{n(LT)}{n(T)} = \frac{10}{25} = 0{,}4.$$
</div>

## Sơ đồ cây và tính độc lập

Khi một phép thử gồm nhiều bước liên tiếp, **sơ đồ cây** giúp trực quan hoá từng nhánh điều kiện: xác suất dọc theo một nhánh chính là tích các xác suất trên nhánh đó.

<div class="content-box insight-box textbook-block" markdown="1">
**Biến cố độc lập.** Nếu $A$ và $B$ độc lập (việc $B$ xảy ra không ảnh hưởng đến $A$), thì $P(A \mid B) = P(A)$ và $P(AB) = P(A)\cdot P(B)$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $P(B) = 0{,}5$ và $P(AB) = 0{,}2$. Tính $P(A \mid B)$.

<details>
<summary>Đáp án</summary>

$P(A \mid B) = \frac{P(AB)}{P(B)} = \frac{0{,}2}{0{,}5} = 0{,}4$.

</details>

**Bài tập 2 (Thông hiểu).** Gieo một con xúc xắc cân đối $1$ lần. Biết kết quả là số chẵn, tính xác suất để số chấm xuất hiện lớn hơn $3$.

<details>
<summary>Đáp án</summary>

Không gian mẫu thu gọn khi biết số chẵn là $B = \{2, 4, 6\}$ ($n(B) = 3$).
Các số lớn hơn $3$ trong $B$ là $\{4, 6\}$ ($n(AB) = 2$).
Vậy $P(A \mid B) = \frac{2}{3}$.

</details>

**Bài tập 3 (Vận dụng).** Một lô hàng có $12$ sản phẩm, trong đó có $3$ phế phẩm. Lấy ngẫu nhiên lần lượt $2$ sản phẩm không hoàn lại để kiểm tra. Tính xác suất để sản phẩm thứ nhất tốt và sản phẩm thứ hai là phế phẩm.

<details>
<summary>Đáp án</summary>

- Xác suất sản phẩm thứ nhất tốt: $P(T_1) = \frac{9}{12} = \frac{3}{4}$.
- Sau khi lấy $1$ sản phẩm tốt, còn $11$ sản phẩm với $3$ phế phẩm, nên $P(P_2 \mid T_1) = \frac{3}{11}$.
- Xác suất cần tìm: $P(T_1 P_2) = \frac{3}{4}\cdot \frac{3}{11} = \frac{9}{44}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $P(A \mid B) = \frac{P(AB)}{P(B)}$ (với $P(B) > 0$).
- Quy tắc nhân: $P(AB) = P(B)\cdot P(A \mid B)$.
</div>
