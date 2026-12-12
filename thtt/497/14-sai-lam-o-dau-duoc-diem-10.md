---
layout: thtt_article
title: "Sai lầm ở đâu?: Giải đáp Đúng hay sai! & Được điểm 10!"
slug: 14-sai-lam-o-dau-duoc-diem-10
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Anh Vũ"
issue: 497
month: "11"
year: 2018
magazine_pages: "47"
pages: [55]
lang: vi
permalink: /thtt/497/14-sai-lam-o-dau-duoc-diem-10/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Đúng hay sai! *(Đề đăng trên TH&TT số 493, tháng 7 năm 2018)*

**Phân tích.** Dễ thấy $x = -1$ không là nghiệm của phương trình. Lời giải của bạn học sinh đó đã sai khi nhân lượng liên hợp $x + \sqrt{x+2}$ vào cả tử và mẫu mà không xét trường hợp lượng liên hợp này có thể bằng $0$, dẫn tới nghiệm ngoại lai.

**Lời giải đúng.** ĐK: $x \ge -2$. Khi đó

$$(1) \Leftrightarrow \dots \Leftrightarrow \left[\begin{aligned} &x = 2 \\ &x^2 - x - 8 = -\frac{2(x+6+2\sqrt{x+2})}{\sqrt{x+2}+2} \qquad (2) \end{aligned}\right.$$

$$(2) \Leftrightarrow \dots \Leftrightarrow x^2 - x - 2 = -2\left(\frac{x-\sqrt{x+2}}{\sqrt{x+2}+2}\right). \qquad (*)$$

Xét hai trường hợp:
- **TH1:** $x + \sqrt{x+2} = 0 \Leftrightarrow \sqrt{x+2} = -x \Leftrightarrow \begin{cases} -x \ge 0 \\ x+2 = (-x)^2 \end{cases} \Leftrightarrow x = -1$: không thỏa mãn $(*)$.
- **TH2:** $x + \sqrt{x+2} \neq 0 \Leftrightarrow x \neq -1$. Khi đó

$$(*) \Leftrightarrow \dots \Leftrightarrow \left[\begin{aligned} &x^2 - x - 2 = 0 & (3) \\ &(\sqrt{x+2}+2)(x+\sqrt{x+2}) = -2. & (4) \end{aligned}\right.$$

Khi đó giải như cũ, hệ $(3), (4)$ có nghiệm $x = 2$ và $x = 2(1-\sqrt{3})$. Vậy $(1)$ có nghiệm: $x = 2, \; x = 2(1-\sqrt{3})$.

*(KIHIVI)*

## Được điểm 10!

Sau khi học xong bài giá trị lớn nhất, giá trị nhỏ nhất của hàm số, thầy giáo cho một bài tập cho lớp 12A1 và yêu cầu các em về nhà suy nghĩ hôm sau tiết bài tập xung phong lên bảng giải, nếu đúng sẽ được điểm 10.

**Bài toán.** *Cho $x, y$ là các số thực thỏa mãn $x^2 - 3y^2 = 1$. Đặt $P = \dfrac{3y^2 + 12xy + x^2 + 1}{2xy + 2x^2 - 1}$. Khẳng định nào sau đây đúng?*
- **A.** $P$ có giá trị nhỏ nhất bằng $-6$ và $P$ không có giá trị lớn nhất.
- **B.** $P$ không có giá trị nhỏ nhất và $P$ không có giá trị lớn nhất.
- **C.** $P$ không có giá trị nhỏ nhất và $P$ có giá trị lớn nhất bằng $3$.
- **D.** $P$ có giá trị nhỏ nhất bằng $-6$ và $P$ có giá trị lớn nhất bằng $3$.

Tiết bài tập hôm sau tại lớp 12A1, bạn Mỹ Linh đã xung phong giải bài toán trên. Dưới đây là lời giải của bạn Mỹ Linh:

**Bài giải.** Với $x^2 - 3y^2 = 1$, ta có

$$P = \frac{3y^2+12xy+x^2+x^2-3y^2}{2xy+2x^2-(x^2-3y^2)} = \frac{2x^2+12xy}{x^2+2xy+3y^2}.$$

Với $y = 0$ thì $P = 2$. Với $y \neq 0$, ta có:

$$P = \frac{2\left(\dfrac{x}{y}\right)^2 + 12\dfrac{x}{y}}{\left(\dfrac{x}{y}\right)^2 + 2\dfrac{x}{y} + 3}.$$

Đặt $t = \dfrac{x}{y}, \; t \in \mathbb{R}$. Khi đó $P = \dfrac{2t^2+12t}{t^2+2t+3}$. Xét hàm số $f(t) = \dfrac{2t^2+12t}{t^2+2t+3}$ trên $\mathbb{R}$. Ta có:

$$f'(t) = \frac{-8t^2+12t+36}{(t^2+2t+3)^2} = 0 \Leftrightarrow t = -\frac{3}{2}, \; t = 3.$$

Ta có bảng biến thiên:

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-28-sai-lam-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(t) trong bài Được điểm 10">
<figcaption>Bảng biến thiên của hàm số $f(t)$.</figcaption>
</figure>

Từ BBT ta thấy $-6 \le f(t) \le 3 \; \forall t \Rightarrow \min f(t) = f(-3/2) = -6, \; \max f(t) = f(3) = 3$. Mà $P = f(t) \Rightarrow \min P = -6, \; \max P = 3$. Chọn đáp án **D**.

Sau khi giải xong cả lớp "ồ lên": Mỹ Linh 10 điểm rồi. *Theo bạn, Mỹ Linh có được 10 điểm không?*

*(Nguyễn Anh Vũ — GV THPT Nguyễn Bỉnh Khiêm, Bình Định)*
