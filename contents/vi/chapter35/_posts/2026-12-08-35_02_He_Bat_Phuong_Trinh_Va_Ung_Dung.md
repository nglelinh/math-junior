---
layout: post
title: "Hệ bất phương trình bậc nhất hai ẩn và ứng dụng tối ưu"
chapter: '35'
order: 2
lang: vi
categories:
- chapter35
lesson_type: required
excerpt: "Biểu diễn miền nghiệm đa giác của hệ bất phương trình bậc nhất hai ẩn và tìm giá trị lớn nhất, nhỏ nhất của F(x, y) = ax + by tại các đỉnh."
---

Khi một nhà máy sản xuất bị ràng buộc đồng thời bởi nhiều giới hạn — nguyên liệu, nhân công, diện tích kho — giao của các nửa mặt phẳng ràng buộc tạo thành một **miền đa giác**. Muốn tối đa hoá lợi nhuận $F(x; y) = ax + by$, ta không cần thử vô số điểm bên trong mà chỉ cần kiểm tra đúng **các đỉnh của đa giác**!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- biểu diễn **miền nghiệm của hệ bất phương trình bậc nhất hai ẩn** bằng cách lấy giao các nửa mặt phẳng;
- tìm toạ độ các **đỉnh của miền đa giác** bằng cách giải hệ phương trình các đường biên;
- tìm giá trị lớn nhất / nhỏ nhất của biểu thức $F = ax + by$ trên miền đa giác để giải bài toán kinh tế, sản xuất.

</div>

## Tìm GTLN, GTNN trên miền đa giác nghiệm

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Nguyên lí cực trị ở đỉnh).** Giá trị lớn nhất (GTLN) và giá trị nhỏ nhất (GTNN) của biểu thức tuyến tính $F(x; y) = ax + by$ trên một miền đa giác lồi (miền đóng, bị chặn) luôn đạt được tại **ít nhất một trong các đỉnh** của đa giác đó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm giá trị lớn nhất của $F(x; y) = x + 2y$ với $(x; y)$ thoả mãn hệ:
$$\begin{cases} x \ge 0 \\ y \ge 0 \\ x + y \le 6 \\ x \le 4. \end{cases}$$

- Vẽ $4$ đường biên, ta thu được miền tứ giác $OABC$ có $4$ đỉnh: $O(0; 0)$, $A(4; 0)$, $B(4; 2)$ (giao của $x=4$ và $x+y=6$), và $C(0; 6)$.
- Tính giá trị $F(x; y) = x + 2y$ tại $4$ đỉnh:
  $F(0; 0) = 0$; $\;F(4; 0) = 4$; $\;F(4; 2) = 8$; $\;F(0; 6) = \mathbf{12}$.
- Vậy giá trị lớn nhất là $F_{\max} = 12$ tại đỉnh $C(0; 6)$.
</div>

## Minh hoạ: Đường đồng mức $F = x + 2y$ trượt qua các đỉnh

Hãy quan sát đường thẳng đứt nét $x + 2y = F$ trượt tịnh tiến qua miền đa giác $OABC$: khi $F$ tăng dần, đường đồng mức rời khỏi đa giác tại điểm cuối cùng chính là đỉnh tối ưu $(0; 6)$:

{% include interactive-frame.html path="interactives/chapter35/linear-programming.html" title="Minh hoạ: Tối ưu tuyến tính trên miền đa giác" description="Animation đường mức F = x + 2y trượt tìm giá trị lớn nhất trên miền nghiệm đa giác." height="330px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Miền nghiệm của hệ $\begin{cases} x \ge 0 \\ y \ge 0 \\ x + y \le 3 \end{cases}$ là hình gì và có các đỉnh nào?

<details>
<summary>Đáp án</summary>

Là miền tam giác vuông có $3$ đỉnh: $(0; 0)$, $(3; 0)$ và $(0; 3)$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm GTNN của $F = 2x + 3y$ trên miền tam giác có các đỉnh $(1; 1)$, $(4; 1)$ và $(2; 5)$.

<details>
<summary>Đáp án</summary>

Tính tại $3$ đỉnh: $F(1; 1) = 5$; $F(4; 1) = 11$; $F(2; 5) = 19$. Vậy $F_{\min} = 5$ tại $(1; 1)$.

</details>

**Bài tập 3 (Vận dụng).** Một xưởng sản xuất bàn ($x$) và ghế ($y$). Mỗi chiếc bàn lãi $400$ nghìn đồng, mỗi chiếc ghế lãi $300$ nghìn đồng. Giới hạn sản xuất thoả mãn $x \ge 0, y \ge 0$, $2x + y \le 10$ và $x + y \le 6$. Tính số bàn và ghế cần làm để tổng tiền lãi $F = 400x + 300y$ lớn nhất.

<details>
<summary>Đáp án</summary>

Các đỉnh của miền tứ giác: $(0; 0)$, $(5; 0)$ (từ $2x = 10$), $(4; 2)$ (giao của $2x+y=10$ và $x+y=6$), và $(0; 6)$.
Tính $F$: $F(0; 0) = 0$; $F(5; 0) = 2\,000$; $F(4; 2) = 1\,600 + 600 = \mathbf{2\,200}$; $F(0; 6) = 1\,800$.
Vậy lãi lớn nhất là $2\,200$ nghìn đồng ($2{,}2$ triệu) khi làm **$4$ bàn và $2$ ghế**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hệ BPT $\to$ vẽ từng đường biên $\to$ gạch phần không thuộc miền nghiệm $\to$ tìm toạ độ các đỉnh $\to$ thay vào $F = ax + by$ chọn GTLN/GTNN.
</div>
