---
layout: thtt_article
title: "Một hướng giải nhanh trắc nghiệm về cực trị hàm trùng phương"
slug: 05-mot-huong-giai-nhanh-trac-nghiem-ve-cuc-tri-ham-trung-phuong
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
author: "Nguyễn Hoàng Nam (GV THPT Tây Sơn, Bình Định)"
issue: 474
month: "12"
year: 2016
magazine_pages: "6–7, tiếp tr. 27"
pages: [8, 9, 29]
lang: vi
permalink: /thtt/474/05-mot-huong-giai-nhanh-trac-nghiem-ve-cuc-tri-ham-trung-phuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/photos/header-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

## I. Cơ sở lý thuyết

**1.** Xét hàm số $y = ax^4 + bx^2 + c$.

- Hàm số không có điểm cực trị $\Leftrightarrow a = b = 0$.
- Hàm số có một điểm cực trị $\Leftrightarrow a = 0, b \neq 0$ hoặc $a \neq 0, ab \ge 0$.
- Hàm số có ba điểm cực trị $\Leftrightarrow ab < 0$.

**2.** Đồ thị $(C_1)$ của hàm số $y = k(x^4 - 2a^2 x^2) + b$ ($k \neq 0, a > 0$) có ba điểm cực trị là $A(0; b)$, $B(-a; -ka^4 + b)$, $C(a; -ka^4 + b)$. Gọi $H$ là trung điểm của $BC$, ta có:

$$AH = |k|a^4, \quad BC = 2a, \quad AB = AC = \sqrt{a^2 + k^2 a^8}.$$

**3.** Đồ thị $(C_2)$ của hàm số $y = k(x^4 - 2a^2 x^2)$ ($k \neq 0, a > 0$) có ba điểm cực trị là $A(0; 0)$, $B(-a; -ka^4)$, $C(a; -ka^4)$. Gọi $H$ là trung điểm của đoạn thẳng $BC$, ta có:

$$AH = |k|a^4, \quad BC = 2a, \quad AB = AC = \sqrt{a^2 + k^2 a^8}.$$

*Nhận xét 1.* Tam giác tạo bởi ba điểm cực trị của đồ thị $(C_2)$ là ảnh tam giác tạo bởi ba điểm cực trị của đồ thị $(C_1)$ qua phép tịnh tiến theo vectơ $\vec{u}(0; -b)$.

*Nhận xét 2.* Nếu tính chất của $\triangle ABC$ chuyển đổi được về mối liên hệ giữa độ dài của các đoạn thẳng $AB, AC, BC, AH$ thì thay vì xét hàm số $y = k(x^4 - 2a^2 x^2) + b$ ($k \neq 0, a > 0$) ta chỉ cần xét hàm số $y = k(x^4 - 2a^2 x^2)$ ($k \neq 0, a > 0$).

*Nhận xét 3.* Một số trường hợp thường gặp:

- $\triangle ABC$ vuông cân tại $A \Leftrightarrow AH = \dfrac{BC}{2}$.
- $\triangle ABC$ đều $\Leftrightarrow AH = \dfrac{BC\sqrt{3}}{2}$.
- $\triangle ABC$ có diện tích bằng $q \Leftrightarrow AH \cdot BC = 2q$.
- $\triangle ABC$ có bán kính đường tròn ngoại tiếp bằng $R \Leftrightarrow 2R = \dfrac{AB^2}{AH}$.

## II. Bài tập áp dụng

### Bài toán 1
Cho hàm số $y = (m - 1)x^4 + (m^2 - 4m + 3)x^2 + 2017$ ($m$ là tham số).

**Câu hỏi 1.** Với giá trị nào của $m$ thì hàm số không có điểm cực trị?
- A. $m = 1$ &emsp; B. $m = 3$ &emsp; C. $m = -3$ &emsp; D. Không tồn tại $m$

**Câu hỏi 2.** Với giá trị nào của $m$ thì hàm số có một điểm cực trị?
- A. $m = 1$ &emsp; B. $m = 1, m \ge 3$ &emsp; C. $m \ge 3$ &emsp; D. $1 \neq m < 3$

**Câu hỏi 3.** Với giá trị nào của $m$ thì hàm số có ba điểm cực trị?
- A. $m > 1$ &emsp; B. $m > 3$ &emsp; C. $m < 3$ &emsp; D. $1 \neq m < 3$

**Đáp án:** Câu hỏi 1: **A** &emsp; Câu hỏi 2: **C** &emsp; Câu hỏi 3: **D**

### Bài toán 2
Cho hàm số $y = x^4 - 2(m - 1)x^2 + m^4 - 3m^2 + 2017$ ($m$ là tham số).

**Câu hỏi 1.** Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác vuông?
- A. $m = 2$ &emsp; B. $m = 3$ &emsp; C. $m = 4$ &emsp; D. $m = 5$

**Câu hỏi 2.** Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác đều?
- A. $m = \sqrt[3]{3} - 1$ &emsp; B. $m = \sqrt[3]{3} + 1$ &emsp; C. $m = \sqrt[3]{3}$ &emsp; D. $m = \sqrt[6]{3} + 1$

**Câu hỏi 3.** Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác có diện tích bằng $32$?
- A. $m = 5$ &emsp; B. $m = 3$ &emsp; C. $m = 4$ &emsp; D. $m = 2$

**Câu hỏi 4.** Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác có một góc bằng $120^\circ$?
- A. $m = \sqrt[3]{3} + 1$ &emsp; B. $m = 2 - \dfrac{1}{\sqrt[3]{3}}$ &emsp; C. $m = \dfrac{1}{\sqrt[3]{3}} + 1$ &emsp; D. $m = 2 + \dfrac{1}{\sqrt[3]{3}}$

**Câu hỏi 5.** Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác có một góc bằng $30^\circ$?
- A. $m = 1 + \sqrt[3]{(2 + \sqrt{3})^2}$ &emsp; B. $m = \dfrac{1 + \sqrt[3]{3}}{\sqrt[3]{3}}$ &emsp; C. $m = \dfrac{1}{\sqrt[3]{3}} + 1$, $m = 1 + \sqrt[3]{7 + 4\sqrt{3}}$ &emsp; D. $m = \sqrt[3]{2 - \sqrt{3}}$

**Câu hỏi 6.** Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác có bán kính đường tròn ngoại tiếp bằng $1$?
- A. $m = 2$ &emsp; B. $m = \dfrac{-1 + \sqrt{5}}{2}$ &emsp; C. $m = \dfrac{1 + \sqrt{5}}{2}$ &emsp; D. $m = 2$, $m = \dfrac{1 + \sqrt{5}}{2}$

**Câu hỏi 7.** Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác có chu vi bằng $2 + \sqrt{8}$?
- A. $m = 2$ &emsp; B. $m = 3$ &emsp; C. $m = 4$ &emsp; D. $m = \sqrt{2}$

**Câu hỏi 8.** Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác có bán kính đường tròn nội tiếp bằng $1$?
- A. $m = 2$ &emsp; B. $m = 3$ &emsp; C. $m = 4$ &emsp; D. Không tồn tại $m$

**Hướng dẫn giải.** Xét hàm số $y = x^4 - 2(m - 1)x^2$. Đặt $a^2 = m - 1$ ($a > 0$). Ta có $AH = a^4$, $BC = 2a$, $AB = AC = \sqrt{a^2 + a^8}$.

- **Câu hỏi 1.** Ta có $BC = 2AH \Rightarrow a^4 = a \Rightarrow a^2 = 1 \Rightarrow m = 2$. Chọn đáp án **A**.
- **Câu hỏi 2.** Ta có $AH = \dfrac{BC\sqrt{3}}{2} \Rightarrow a^4 = a\sqrt{3} \Rightarrow a^2 = \sqrt[3]{3} \Rightarrow m = \sqrt[3]{3} + 1$. Chọn đáp án **B**.
- **Câu hỏi 3.** Ta có $AH \cdot BC = 64 \Rightarrow a^5 = 32 \Rightarrow a^2 = 4 \Rightarrow m = 5$. Chọn đáp án **A**.
- **Câu hỏi 4.** Ta có $\tan 30^\circ = \dfrac{2AH}{BC} \Rightarrow a^3 = \dfrac{1}{\sqrt{3}} \Rightarrow a^2 = \dfrac{1}{\sqrt[3]{3}} \Rightarrow m = 1 + \dfrac{1}{\sqrt[3]{3}}$. Chọn đáp án **C**.
- **Câu hỏi 5.**
  + $\widehat{A} = 120^\circ \Rightarrow m = 1 + \dfrac{1}{\sqrt[3]{3}}$.
  + $\widehat{A} = 30^\circ \Rightarrow \tan 15^\circ = \dfrac{BC}{2AH} = \dfrac{1}{a^3} \Rightarrow a^3 = \dfrac{1}{2 - \sqrt{3}} \Rightarrow a^2 = \sqrt[3]{7 + 4\sqrt{3}} \Rightarrow m = 1 + \sqrt[3]{7 + 4\sqrt{3}}$.
  Chọn đáp án **C**.
- **Câu hỏi 6.** Ta có $AB^2 = 2 \cdot AH \Rightarrow a^2 + a^8 = 2a^4 \Rightarrow a^2 = 1$, $a^2 = \dfrac{-1 + \sqrt{5}}{2} \Rightarrow m = 2$, $m = \dfrac{1 + \sqrt{5}}{2}$. Chọn đáp án **D**.
- **Câu hỏi 7.** Ta có $2AB + BC = 2 + \sqrt{8} \Rightarrow \sqrt{a^2 + a^8} + a = 1 + \sqrt{2}$. Hàm số $y = \sqrt{a^2 + a^8} + a$ đồng biến trên khoảng $(0; +\infty) \Rightarrow a = 1 \Rightarrow m = 2$. Chọn đáp án **A**.
- **Câu hỏi 8.** Ta có $r = \dfrac{S}{p} = \dfrac{a^5}{a + \sqrt{a^2 + a^8}} = \dfrac{\sqrt{1 + a^6} - 1}{a^2} = 1 \Rightarrow a^2 = 2 \Rightarrow m = 3$. Chọn đáp án **B**.

### Bài toán 3
Cho hàm số $y = -2x^4 + 3mx^2 + m^4 - 5m^2 + 1$ ($m$ là tham số).

**Câu hỏi 1.** Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác có diện tích bằng $2$?
- A. $m = \dfrac{4}{3}$ &emsp; B. $m = \dfrac{3}{4}$ &emsp; C. $m = \dfrac{4\sqrt[5]{4}}{3}$ &emsp; D. $m = \dfrac{2}{3}$

**Câu hỏi 2.** Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác có độ dài cạnh bên bằng $\dfrac{3}{2}$ độ dài cạnh đáy?
- A. $m = \sqrt[3]{2}$ &emsp; B. $m = \dfrac{4\sqrt[3]{2}}{3}$ &emsp; C. $m = \dfrac{3\sqrt[3]{2}}{4}$ &emsp; D. $m = \dfrac{\sqrt[3]{2}}{3}$

**Hướng dẫn giải.** Xét hàm số $y = -2\left(x^4 - \dfrac{3m}{2}x^2\right)$. Đặt $a^2 = \dfrac{3m}{4}$ ($a > 0$). Ta có $AH = 2a^4$, $BC = 2a$, $AB = AC = \sqrt{a^2 + 4a^8}$.

- **Câu hỏi 1.** Ta có $AH \cdot BC = 4 \Rightarrow a^5 = 1 \Rightarrow a^2 = 1 \Rightarrow m = \dfrac{4}{3}$. Chọn đáp án **A**.
- **Câu hỏi 2.** Ta có $AB = \dfrac{3}{2}BC \Rightarrow \sqrt{a^2 + 4a^8} = 3a \Rightarrow a^2 = \sqrt[3]{2} \Rightarrow m = \dfrac{4\sqrt[3]{2}}{3}$. Chọn đáp án **B**.

## III. Bài tập tự luyện

1. Cho hàm số $y = x^4 - 2(m + 1)x^2 + m^2$ ($m$ là tham số). Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác vuông?
   - A. $m = 0$ &emsp; B. $m = 1$ &emsp; C. $m = 2$ &emsp; D. $m = 3$
2. Cho hàm số $y = -x^4 - 2(m - 1)x^2 + m + 1$ ($m$ là tham số). Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác có diện tích bằng $32$?
   - A. $m = 4$ &emsp; B. $m = -4$ &emsp; C. $m = \pm 4$ &emsp; D. Đáp án khác.
3. Cho hàm số $y = x^4 + (3m + 1)x^2 - 3$ ($m$ là tham số). Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác có độ dài cạnh đáy bằng $\dfrac{2}{3}$ độ dài cạnh bên?
   - A. $m = \dfrac{5}{3}$ &emsp; B. $m = -\dfrac{5}{3}$ &emsp; C. $m = -\dfrac{4}{3}$ &emsp; D. $m = -1$
4. Cho hàm số $y = x^4 + 2(m - 2)x^2 + m^2 - 5m + 5$ ($m$ là tham số). Với giá trị nào của $m$ thì đồ thị hàm số có ba điểm cực trị tạo thành tam giác đều?
   - A. $m = 2 + \sqrt[3]{3}$ &emsp; B. $m = \dfrac{1}{2 - \sqrt[3]{3}}$ &emsp; C. $m = 2 - \sqrt[3]{3}$ &emsp; D. $m = -\sqrt[3]{3}$
