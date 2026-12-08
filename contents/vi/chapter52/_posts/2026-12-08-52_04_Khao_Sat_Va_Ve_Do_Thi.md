---
layout: post
title: "Khảo sát sự biến thiên và vẽ đồ thị hàm số"
chapter: '52'
order: 4
lang: vi
categories:
- chapter52
lesson_type: required
excerpt: "Sơ đồ khảo sát và vẽ đồ thị ba họ hàm số trọng tâm: hàm bậc ba, hàm phân thức bậc nhất trên bậc nhất và bậc hai trên bậc nhất."
---

Ghép bốn mảnh ghép lại — tập xác định, đạo hàm xét chiều biến thiên/cực trị, giới hạn tìm tiệm cận, và bảng biến thiên — ta có quy trình **khảo sát và vẽ đồ thị** chuẩn xác cho ba họ hàm số xuất hiện dày đặc nhất trong đề thi tốt nghiệp THPT.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện đầy đủ các bước khảo sát sự biến thiên và vẽ đồ thị hàm số;
- nhận diện nhanh hình dáng, tâm đối xứng và dấu các hệ số từ đồ thị của **hàm bậc ba**, **hàm phân thức $\dfrac{ax+b}{cx+d}$** và **hàm $\dfrac{ax^2+bx+c}{mx+n}$**.

</div>

## Ba họ hàm số trọng tâm

1. **Hàm bậc ba $y = ax^3 + bx^2 + cx + d$ ($a \neq 0$):**
   - Nhánh ngoài cùng bên phải đi **lên** ($+\infty$) khi $a > 0$, đi **xuống** ($-\infty$) khi $a < 0$.
   - Có $2$ cực trị khi $y' = 0$ có $2$ nghiệm phân biệt ($\Delta' = b^2 - 3ac > 0$), hoặc luôn đồng/nghịch biến trên $\mathbb{R}$ khi $\Delta' \le 0$.
   - Luôn có **tâm đối xứng** là điểm uốn (nghiệm của $y'' = 0$, tức $x = -\dfrac{b}{3a}$).
2. **Hàm phân thức $y = \dfrac{ax + b}{cx + d}$ ($c \neq 0, ad - bc \neq 0$):**
   - Đạo hàm $y' = \dfrac{ad - bc}{(cx + d)^2}$ luôn giữ một dấu cố định (không có cực trị!).
   - Giao điểm của TCĐ ($x = -\dfrac{d}{c}$) và TCN ($y = \dfrac{a}{c}$) là **tâm đối xứng** của đồ thị.
3. **Hàm phân thức $y = \dfrac{ax^2 + bx + c}{mx + n}$ ($a \neq 0, m \neq 0$, tử không chia hết cho mẫu):**
   - Có $1$ TCĐ và $1$ TCX ($y = \alpha x + \beta$); giao điểm hai tiệm cận là tâm đối xứng.
   - Có $2$ cực trị (1 CĐ, 1 CT) nếu $y' = 0$ có $2$ nghiệm phân biệt, hoặc không có cực trị nếu $y'$ không đổi dấu.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Khảo sát hàm số $y = \dfrac{2x - 1}{x - 1}$.
- Tập xác định: $D = \mathbb{R} \setminus \{1\}$.
- Đạo hàm: $y' = \dfrac{2(-1) - (-1)(1)}{(x - 1)^2} = \dfrac{-1}{(x - 1)^2} < 0 \;\forall x \neq 1 \implies$ nghịch biến trên $(-\infty; 1)$ và $(1; +\infty)$.
- TCĐ: $x = 1$; TCN: $y = 2$. Tâm đối xứng $I(1; 2)$.
- Giao trục tung: $(0; 1)$; giao trục hoành: $\left(\dfrac{1}{2}; 0\right)$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm toạ độ tâm đối xứng của đồ thị hàm số $y = \dfrac{3x + 2}{x - 2}$.

<details>
<summary>Đáp án</summary>

TCĐ: $x = 2$, TCN: $y = 3$. Tâm đối xứng là giao điểm $I(2; 3)$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm toạ độ điểm uốn (tâm đối xứng) của đồ thị hàm bậc ba $y = x^3 - 6x^2 + 9x - 1$.

<details>
<summary>Đáp án</summary>

$y' = 3x^2 - 12x + 9$, $y'' = 6x - 12 = 0 \implies x = 2$.
Tại $x = 2$: $y(2) = 8 - 24 + 18 - 1 = 1$. Tâm đối xứng là $I(2; 1)$.

</details>

**Bài tập 3 (Vận dụng).** Hàm số bậc ba $y = ax^3 + bx^2 + cx + d$ có đồ thị cắt trục tung tại điểm $(0; 2)$, nhánh bên phải đi lên, đạt cực trị tại $x = -1$ và $x = 1$. Xác định dấu của $a, c, d$.

<details>
<summary>Đáp án</summary>

- Nhánh bên phải đi lên $\implies a > 0$.
- Cắt $Oy$ tại $(0; 2) \implies d = 2 > 0$.
- Hai cực trị trái dấu ($-1$ và $1$) nằm ở hai phía trục $Oy$: tích hai nghiệm của $y' = 3ax^2 + 2bx + c = 0$ là $\dfrac{c}{3a} = (-1)(1) = -1 < 0$. Vì $a > 0$ nên $c < 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhìn nhánh phải cùng của hàm đa thức để biết ngay dấu hệ số cao nhất $a$.
- Giao điểm hai tiệm cận của hàm phân thức luôn là **tâm đối xứng** của đồ thị.
</div>
