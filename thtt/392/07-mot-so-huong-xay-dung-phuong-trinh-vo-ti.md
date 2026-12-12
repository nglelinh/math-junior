---
layout: thtt_article
title: "Một số hướng xây dựng phương trình vô tỉ"
slug: "07-mot-so-huong-xay-dung-phuong-trinh-vo-ti"
section: "Diễn đàn dạy học toán"
author: "Trịnh Xuân Tình (GV THPT Phú Xuyên B, Hà Nội)"
issue: 392
month: "02"
year: 2010
magazine_pages: "8–10"
pages: "8–10"
lang: vi
permalink: /thtt/392/07-mot-so-huong-xay-dung-phuong-trinh-vo-ti/
---

Như chúng ta đã biết phương trình (PT) vô tỉ có khá nhiều dạng và phương pháp giải khác nhau. Người giáo viên ngoài nắm được các dạng phương trình và cách giải chúng để hướng dẫn học sinh nên cần phải biết xây dựng lên các đề toán để làm tài liệu cho việc giảng dạy. Trong bài viết này tôi xin trình bày một số hướng xây dựng PT vô tỉ, hi vọng sẽ đem đến cho bạn đọc những điều bổ ích.

### Hướng 1. Xây dựng phương trình từ các đẳng thức

Xuất phát từ một đẳng thức nào đó, chúng ta có thể xây dựng lên các PT vô tỉ. Chẳng hạn từ đẳng thức $(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b)(b + c)(c + a)$ ta có:

$$a^3 + b^3 + c^3 = (a + b + c)^3 \Leftrightarrow (a + b)(b + c)(c + a) = 0 \qquad (*)$$

Bằng cách chọn $a, b, c$ sao cho $a^3 + b^3 + c^3 = (a + b + c)^3$ ta sẽ tạo ra được PT vô tỉ chứa căn bậc ba.

- Cho $a = \sqrt[3]{3x^2 - x + 2001}$, $b = -\sqrt[3]{3x^2 - 7x + 2002}$, $c = -\sqrt[3]{6x - 2003}$ thì $a^3 + b^3 + c^3 = 2002$. Ta được:
  **Bài toán 1** *(T2/305 THTT)*. Giải phương trình $\sqrt[3]{3x^2 - x + 2001} - \sqrt[3]{3x^2 - 7x + 2002} - \sqrt[3]{6x - 2003} = \sqrt[3]{2002}$.
- Cho $a = \sqrt[3]{3x + 1}$, $b = \sqrt[3]{5 - x}$, $c = \sqrt[3]{2x - 9}$ thì $a^3 + b^3 + c^3 = 4x - 3$. Ta được:
  **Bài toán 2** *(T4/326 THTT)*. Giải phương trình $\sqrt[3]{3x + 1} + \sqrt[3]{5 - x} + \sqrt[3]{2x - 9} - \sqrt[3]{4x - 3} = 0$.
- Cho $a = \sqrt[3]{7x + 1}$, $b = -\sqrt[3]{x^2 - x - 8}$, $c = \sqrt[3]{x^2 - 8x - 1}$ thì $a^3 + b^3 + c^3 = 8$. Ta được:
  **Bài toán 3** *(Bài đề nghị Olympic 30/4 – Lần V)*. Giải phương trình $\sqrt[3]{7x + 1} - \sqrt[3]{x^2 - x - 8} + \sqrt[3]{x^2 - 8x - 1} = 2$.
- Cho $a = \sqrt[3]{6x + 5}$, $b = \sqrt[3]{4 - 3x}$, $c = \sqrt[3]{x - 2}$ thì $a^3 + b^3 + c^3 = 4x + 7$. Ta được:
  **Bài toán 4.** Giải phương trình $\sqrt[3]{6x + 5} + \sqrt[3]{4 - 3x} + \sqrt[3]{x - 2} = \sqrt[3]{4x + 7}$.

Sử dụng kết quả $(*)$ ta thấy các phương trình trên đều đưa về dạng $(a + b)(b + c)(c + a) = 0$ và việc giải PT tích này là khá đơn giản.

### Hướng 2. Xây dựng phương trình từ các hệ đối xứng loại II

Xét hệ phương trình:

$$\begin{cases} (\alpha x + \beta)^2 = ay + b & (1) \\ (\alpha y + \beta)^2 = ax + b & (2) \end{cases}$$

Từ $(2)$ ta suy ra $\left[\begin{array}{l} \alpha y + \beta = \sqrt{ax + b} \\ \alpha y + \beta = -\sqrt{ax + b} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} y = \dfrac{1}{\alpha}\sqrt{ax + b} - \dfrac{\beta}{\alpha} \\[6pt] y = -\dfrac{1}{\alpha}\sqrt{ax + b} - \dfrac{\beta}{\alpha} \end{array}\right.$, thay vào phương trình $(1)$ ta được:

$$(\alpha x + \beta)^2 = \frac{a}{\alpha}\sqrt{ax + b} + b - \frac{a\beta}{\alpha} \qquad (**)$$

hoặc $(\alpha x + \beta)^2 = -\dfrac{a}{\alpha}\sqrt{ax + b} + b - \dfrac{a\beta}{\alpha}$.

Cách giải các PT dạng này là đặt $\alpha y + \beta = \sqrt{ax + b}$ (hoặc $-\sqrt{ax + b}$) để đưa về hệ PT đối xứng loại II ở trên đã biết cách giải.

- Cho $\alpha = 1, \beta = 1, a = \dfrac{1}{2}, b = \dfrac{3}{2}$ thay vào $(**)$ và biến đổi ta được:
  **Bài toán 5** *(Bài đề nghị Olympic 30/4 – 2003 – Toán 10)*. Giải phương trình $2x^2 + 4x = \sqrt{\dfrac{x + 3}{2}}$.
- Cho $\alpha = 2, \beta = -1, a = 8000, b = 1$ thay vào $(**)$ và biến đổi ta được:
  **Bài toán 6** *(T2/295 THTT)*. Giải phương trình $x^2 - x - 1000\sqrt{1 + 8000x} = 1000$.
- Cho $\alpha = 2, \beta = -3, a = 4, b = 5$ thay vào $(**)$ ta được:
  **Bài toán 7.** Giải phương trình $2x^2 - 6x - 1 = \sqrt{4x + 5}$.

Nếu xét hệ $\begin{cases} (\alpha x + \beta)^3 = ay + b \\ (\alpha y + \beta)^3 = ax + b \end{cases}$ thì bằng cách tương tự ta xây dựng được PT dạng $(\alpha x + \beta)^3 = \dfrac{a}{\alpha}\sqrt[3]{ax + b} + b - \dfrac{a\beta}{\alpha}$.

- Cho $\alpha = 2, \beta = 0, a = 4004, b = -2001$ ta được $(2x)^3 = 2002\sqrt[3]{4004x - 2001} - 2001$. Từ đó ta có:
  **Bài toán 8** *(T3/306 THTT)*. Giải phương trình $\left(\dfrac{8x^3 + 2001}{2002}\right)^3 = 4004x - 2001$.

### Hướng 3. Xây dựng phương trình dựa vào tính đơn điệu của hàm số

Dựa vào kết quả *"Nếu hàm số $y = f(x)$ đơn điệu thì $f(x) = f(y) \Leftrightarrow x = y$"* ta có thể xây dựng được nhiều PT vô tỉ.

- Xét hàm số $f(t) = 2t^3 + t^2 + 1$ đơn điệu trên $[0; +\infty)$, cho $f(x + 1) = f(\sqrt{3x - 1})$ ta được:
  **Bài toán 9.** Giải phương trình $2x^3 + 7x^2 + 5x + 4 = 2(3x - 1)\sqrt{3x - 1}$.
  *(Đặt $y = \sqrt{3x - 1} \ge 0$, ta có hệ $\begin{cases} 2x^3 + 7x^2 + 5x + 4 = 2y^3 \\ 3x - 1 = y^2 \end{cases}$, cộng theo vế được $2(x + 1)^3 + (x + 1)^2 = 2y^3 + y^2 \Rightarrow y = x + 1$.)*
- Xét hàm số $f(t) = t^3 + t$ đơn điệu trên $\mathbb{R}$. Nếu cho $f(2x) = f(\sqrt[3]{6x + 1})$ thì được:
  **Bài toán 10.** Giải phương trình $\sqrt[3]{6x + 1} = 8x^3 - 4x - 1$.
- Nếu cho $f(x + 1) = f(\sqrt[3]{3x^2 + 6x - 5})$ thì ta được:
  **Bài toán 11.** Giải phương trình $x^3 - 2x + 7 = \sqrt[3]{3x^2 + 6x - 5}$.
- Xét hàm số $f(t) = t(1 + \sqrt{t^2 + 2})$ đơn điệu trên $\mathbb{R}$. Cho $f(2x + 3) = f(-3x)$ ta được:
  **Bài toán 12.** Giải phương trình $(2x + 3)\sqrt{4x^2 + 12x + 11} + 3x\sqrt{9x^2 + 2} = -5x - 3$.

### Hướng 4. Xây dựng phương trình vô tỉ dựa vào các phương trình lượng giác

Từ một PT lượng giác đơn giản nào đó, kết hợp với các phép biến đổi lượng giác thì sẽ tìm ra các PT vô tỉ hay.

- Từ PT $\cos 3t = \sin t$ với $t \in [0; \pi]$, ta thấy PT này tương đương với $4\cos^3 t - 3\cos t = \sqrt{1 - \cos^2 t}$. Đặt $x = \cos t$ ta được:
  **Bài toán 13** *(Bài đề nghị Olympic 30/4 – 2003 – Toán 10)*. Giải phương trình $4x^3 - 3x = \sqrt{1 - x^2}$.
- Nếu thay $x$ bởi $x - 1$ ta được bài toán khó hơn:
  **Bài toán 14.** Giải phương trình $4x^3 - 12x^2 + 9x - 1 = \sqrt{2x - x^2}$.
- Từ PT $\cos 3t = \cos\dfrac{t}{2}$ với $t \in [0; \pi] \Leftrightarrow 8\cos^3 t - 6\cos t = \sqrt{2\cos t + 2}$. Đặt $x = 2\cos t$ ta được:
  **Bài toán 15** *(T9/351 THTT)*. Giải phương trình $x^3 - 3x = \sqrt{x + 2}$.

---

**Nhắn tin:** Các bạn đoạt giải thưởng Cuộc thi Giải toán kỉ niệm 45 năm THTT và Cuộc thi giải Toán – Vật lí trên THTT năm học 2008 – 2009 hãy gửi địa chỉ mới về Tòa soạn để nhận giải thưởng và Giấy chứng nhận. — *THTT*
