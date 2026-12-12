---
layout: thtt_article
title: "Một số sai lầm thường gặp khi giải bài toán căn bậc hai và các giải pháp khắc phục"
slug: "mot-so-sai-lam-thuong-gap-khi-giai-bai-toan-can-bac-hai"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Thị Thu Hằng (GV THCS Nguyễn Tất Thành, Can Lộc, Hà Tĩnh)"
issue: 565
month: 7
year: 2024
magazine_pages: "15–20"
pages: "15–20"
lang: vi
permalink: /thtt/565/mot-so-sai-lam-thuong-gap-khi-giai-bai-toan-can-bac-hai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/565/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Trong quá trình giải toán, học sinh THCS thường mắc nhiều sai lầm đáng tiếc khi làm việc với căn bậc hai. Dẫn lời các nhà sư phạm toán học như G. Polya, A.A. Stoliar và J.A. Komensky về tầm quan trọng của việc phân tích và sửa chữa sai lầm kịp thời trong giờ học, bài viết phân loại $8$ nhóm sai lầm phổ biến nhất về căn bậc hai, chỉ ra nguyên nhân và cách khắc phục.

### 1. Nhầm lẫn giữa căn bậc hai và căn bậc hai số học của một số dương $a$

- **Bài toán 1.** *Tìm căn bậc hai số học của $36$ rồi suy ra căn bậc hai của chúng.*
  - *Sai lầm:* Viết $\sqrt{36} = 6 \Rightarrow$ số $36$ có hai căn bậc hai là $\sqrt{36} = 6$ và $\sqrt{36} = -6$.
  - *Cách giải đúng:* Căn bậc hai số học của $36$ là $\sqrt{36} = 6$; còn hai căn bậc hai của $36$ là $\sqrt{36} = 6$ và $-\sqrt{36} = -6$.

- **Bài toán 2.** *Tính $\sqrt{49}$.*
  - *Sai lầm:* Viết $\sqrt{49} = \pm 7$ (tức $\sqrt{49} = 7$ và $\sqrt{49} = -7$).
  - *Cách giải đúng:* $\sqrt{49} = 7$ (vì $7 > 0$ và $7^2 = 49$).

- **Bài toán 3.** *So sánh $9$ và $\sqrt{10}$.*
  - *Sai lầm:* Ghi $9 < \sqrt{10}$ (vì $9 < 10$, hoặc nhầm $9$ có căn bậc hai là $\pm 3$ đều nhỏ hơn $\sqrt{10}$).
  - *Cách giải đúng:* Vì $81 > 10$ nên $\sqrt{81} > \sqrt{10}$, vậy $9 = \sqrt{81} > \sqrt{10}$.

- **Bài toán 4.** *Tính $\sqrt{625}$.*
  - *Sai lầm:* $\sqrt{625} = \sqrt{25} = \sqrt{5}$ (nhầm tưởng căn bậc hai có thể rút gọn liên tiếp như phân số).
  - *Cách giải đúng:* $\sqrt{625} = 25$.

### 2. Quên điều kiện xác định của căn thức $\sqrt{A}$ và quy tắc nhân, chia căn bậc hai

- **Bài toán 1.** *Tìm $x$ biết $\dfrac{\sqrt{x-1}}{\sqrt{x+2}} = 2$.*
  - *Sai lầm:* Bình phương trực tiếp $\dfrac{x-1}{x+2} = 4 \Leftrightarrow x - 1 = 4x + 8 \Leftrightarrow x = -3$ mà không đặt điều kiện.
  - *Cách giải đúng:* ĐKXĐ: $\begin{cases} x - 1 \ge 0 \\ x + 2 > 0 \end{cases} \Leftrightarrow x \ge 1$. Giải phương trình được $x = -3$ (loại vì không thỏa mãn ĐKXĐ). Vậy không tồn tại $x$.

- **Bài toán 2** *(Bài tập 1.29, SBT Cơ bản và Nâng cao Đại số 9).* *Tìm giá trị nhỏ nhất của $A = x + \sqrt{x}$.*
  - *Sai lầm:* Biến đổi $A = \left(\sqrt{x} + \dfrac{1}{2}\right)^2 - \dfrac{1}{4} \ge -\dfrac{1}{4}$ rồi kết luận $\min A = -\dfrac{1}{4}$ khi $\sqrt{x} + \dfrac{1}{2} = 0$ (vô lí vì $\sqrt{x} \ge 0$).
  - *Cách giải đúng:* Điều kiện $x \ge 0$, suy ra $A = x + \sqrt{x} \ge 0$. Do đó $\min A = 0 \Leftrightarrow x = 0$.

### 3. Hiểu sai định nghĩa giá trị tuyệt đối của một số

- **Bài toán 1.** *Rút gọn $A = 2\sqrt{a^2} - 5a$ (với $a < 0$).*
  - *Sai lầm:* $A = 2|a| - 5a = 2a - 5a = -3a$ (quên đổi dấu khi $a < 0$).
  - *Cách giải đúng:* Với $a < 0$ thì $|a| = -a$, nên $A = 2|a| - 5a = -2a - 5a = -7a$.

- **Bài toán 2.** *Tìm $x$ biết $\sqrt{4(1-x)^2} - 6 = 0$.*
  - *Sai lầm:* $2\sqrt{(1-x)^2} = 6 \Leftrightarrow 2(1-x) = 6 \Leftrightarrow x = -2$ (thiếu nghiệm).
  - *Cách giải đúng:* $\sqrt{(1-x)^2} = 3 \Leftrightarrow |1-x| = 3 \Leftrightarrow 1 - x = 3$ hoặc $1 - x = -3 \Leftrightarrow x_1 = -2$ hoặc $x_2 = 4$.

### 4. Chưa nắm vững hằng đẳng thức $\sqrt{A^2} = |A|$

- **Bài toán 1** *(Bài tập 9d, SGK Toán 9, tập 1).* *Tìm $x$ biết $\sqrt{9x^2} = |-12|$.*
  - *Sai lầm:* Ghi $\sqrt{9x^2} = 3x \Rightarrow 3x = 12 \Rightarrow x = 4$.
  - *Cách giải đúng:* $\sqrt{9x^2} = |3x| = 12 \Rightarrow 3x = 12$ hoặc $3x = -12$, vậy $x = 4$ hoặc $x = -4$.

- **Bài toán 2** *(Bài tập 14c, SGK Toán 9, tập 1).* *Rút gọn $\sqrt{(4 - \sqrt{17})^2}$.*
  - *Sai lầm:* Ghi $\sqrt{(4 - \sqrt{17})^2} = 4 - \sqrt{17}$ (vì không xét dấu của $4 - \sqrt{17} < 0$).
  - *Cách giải đúng:* $\sqrt{(4 - \sqrt{17})^2} = |4 - \sqrt{17}| = \sqrt{17} - 4$.

- **Bài toán 3 (Ngụy biện).** *Xét hai số bất kì $a > b$. Từ $(a-b)^2 = (b-a)^2$, lấy căn hai vế suy ra $a - b = b - a \Rightarrow a = b$.*
  - *Chỉ ra sai lầm:* Lấy căn bậc hai hai vế phải thu được $|a-b| = |b-a|$, không thể bỏ dấu giá trị tuyệt đối thành $a - b = b - a$.

- **Bài toán 4.** *Tìm $x$ sao cho $B = \sqrt{16x+16} - \sqrt{9x+9} + \sqrt{4x+4} + \sqrt{x+1}$ ($x \ge -1$) có giá trị bằng $16$.*
  - *Sai lầm:* Rút gọn được $4\sqrt{x+1} = 16 \Leftrightarrow \sqrt{x+1} = 4$, rồi biến đổi rập khuôn thành $16 = \sqrt{(x+1)^2} = |x+1|$ dẫn đến nghiệm ngoại lai $x = -17$.
  - *Cách giải đúng:* Với $x \ge -1$, từ $\sqrt{x+1} = 4$ bình phương hai vế ta có $x + 1 = 16 \Leftrightarrow x = 15$.

### 5. Nhầm lẫn khi cộng, trừ các căn thức đồng dạng

- **Bài toán 1** *(Bài tập 58c, SGK Toán 9, tập 1).* *Rút gọn $\sqrt{20} - \sqrt{45} + 3\sqrt{18} + \sqrt{72}$.*
  - *Sai lầm:* $2\sqrt{5} - 3\sqrt{5} + 9\sqrt{2} + 6\sqrt{2} = -\sqrt{5} + 15\sqrt{2} = 14\sqrt{7}$ (cộng cả biểu thức trong căn).
  - *Cách giải đúng:* $2\sqrt{5} - 3\sqrt{5} + 9\sqrt{2} + 6\sqrt{2} = 15\sqrt{2} - \sqrt{5}$.

### 6. Sai lầm khi đưa thừa số ra ngoài hoặc vào trong dấu căn và giải phương trình căn thức

- **Bài toán 1.** *Rút gọn $A = \sqrt{3^2 x} + \sqrt{(-5)^2 x} - \sqrt{4x}$ (với $x \ge 0$).*
  - *Sai lầm:* $A = 3\sqrt{x} - 5\sqrt{x} - 2\sqrt{x} = -4\sqrt{x}$.
  - *Cách giải đúng:* $A = |3|\sqrt{x} + |-5|\sqrt{x} - |2|\sqrt{x} = 6\sqrt{x}$.

- **Bài toán 2** *(Bài 3b, SBT Toán 9).* *Rút gọn $M = 2x\sqrt{\dfrac{-3}{x}} + \sqrt{-48x}$.*
  - *Sai lầm:* Đưa $x$ vào căn không xét dấu: $M = 2\sqrt{\dfrac{-3x^2}{x}} + 4\sqrt{-3x} = 6\sqrt{-3x}$.
  - *Cách giải đúng:* Điều kiện để $M$ xác định là $x < 0$. Khi đó:
  $$M = -2\sqrt{\frac{-3(-x)^2}{x}} + \sqrt{16\cdot(-3)x} = -2\sqrt{-3x} + 4\sqrt{-3x} = 2\sqrt{-3x}.$$

- **Bài toán 3** *(Bài tập 1, Sách Nâng cao Toán 9 tập 1).* *Giải phương trình $\sqrt{14 - x} = x - 2$.*
  - *Sai lầm:* Bình phương hai vế được $x^2 - 3x - 10 = 0 \Leftrightarrow x = 5$ hoặc $x = -2$ rồi nhận cả hai nghiệm.
  - *Cách giải đúng:* Phương trình tương đương với $\begin{cases} x - 2 \ge 0 \\ (x-2)^2 = 14 - x \end{cases} \Leftrightarrow \begin{cases} x \ge 2 \\ (x-5)(x+2) = 0 \end{cases} \Leftrightarrow x = 5$.

- **Bài toán 4.** *Rút gọn $M = \dfrac{\sqrt{y^2} - \sqrt{xy}}{-y} - \sqrt{\dfrac{x}{y}}$.*
  - *Sai lầm:* Tự động coi $y > 0$ để viết $\sqrt{y^2} = y$ và $y = \sqrt{y}\cdot\sqrt{y}$, thu được duy nhất kết quả $M = -1$.
  - *Cách giải đúng:* ĐKXĐ: $xy \ge 0; y \ne 0$. Xét hai trường hợp:
    - *TH1 ($x \le 0; y < 0$):* $-y = \sqrt{y^2} > 0$, nên
    $$M = \frac{\sqrt{y^2} - \sqrt{xy}}{\sqrt{y^2}} - \sqrt{\frac{x}{y}} = 1 - \sqrt{\frac{x}{y}} - \sqrt{\frac{x}{y}} = 1 - 2\sqrt{\frac{x}{y}}.$$
    - *TH2 ($x \ge 0; y > 0$):*
    $$M = \frac{\sqrt{y}(\sqrt{y} - \sqrt{x})}{-\sqrt{y}\cdot\sqrt{y}} - \sqrt{\frac{x}{y}} = -1 + \frac{\sqrt{x}}{\sqrt{y}} - \frac{\sqrt{x}}{\sqrt{y}} = -1.$$

### 7. Sai lầm khi khai phương một tích, một thương và trục căn thức ở mẫu

- **Bài toán 1** *(Bài tập 32b, SGK Toán 9, tập 1).* *Tính $\sqrt{1,44\cdot 1,21 - 1,44\cdot 0,4}$.*
  - *Sai lầm:* Tách căn của hiệu thành hiệu hai căn $\sqrt{1,44\cdot 1,21} - \sqrt{1,44\cdot 0,4}$ (tuy ngẫu nhiên ra số gần giống nhưng bản chất phép tính sai hoàn toàn: $\sqrt{0,4} \ne 0,2$).
  - *Cách giải đúng:* $\sqrt{1,44\cdot(1,21 - 0,4)} = \sqrt{1,44\cdot 0,81} = 1,2\cdot 0,9 = 1,08$.

- **Bài toán 2.** *Tính a) $\sqrt{81\cdot 256}$; b) $\sqrt{\dfrac{625}{16}}$.*
  - *Sai lầm:* Khai căn hai lần liên tiếp ($\sqrt{81\cdot 256} = \sqrt{9}\cdot\sqrt{16} = 12$ và $\sqrt{\dfrac{625}{16}} = \sqrt{\dfrac{25}{4}} = \dfrac{5}{2}$).
  - *Cách giải đúng:* a) $\sqrt{81}\cdot\sqrt{256} = 9\cdot 16 = 144$; b) $\dfrac{\sqrt{625}}{\sqrt{16}} = \dfrac{25}{4}$.

- **Bài toán 3 (Trục căn thức ở mẫu).** Các lỗi phổ biến khi trục căn thức gồm: chỉ nhân thừa số phụ với một hạng tử trên tử, nhầm biểu thức liên hợp $(A - B)(A + B) = A^2 - B^2$, hoặc rút gọn sai tử và mẫu.
  - *Cách giải đúng:*
    - a) $\dfrac{\sqrt{5}+2}{\sqrt{3}} = \dfrac{\sqrt{3}(\sqrt{5}+2)}{(\sqrt{3})^2} = \dfrac{\sqrt{15}+2\sqrt{3}}{3}$.
    - b) $\dfrac{2}{\sqrt{5}-1} = \dfrac{2(\sqrt{5}+1)}{(\sqrt{5}-1)(\sqrt{5}+1)} = \dfrac{2(\sqrt{5}+1)}{5-1} = \dfrac{\sqrt{5}+1}{2}$.
    - c) $\dfrac{5}{2\sqrt{7}+3} = \dfrac{5(2\sqrt{7}-3)}{(2\sqrt{7})^2 - 3^2} = \dfrac{5(2\sqrt{7}-3)}{28-9} = \dfrac{10\sqrt{7}-15}{19}$.
    - d) $\dfrac{2\sqrt{a}}{2\sqrt{a}+3} = \dfrac{2\sqrt{a}(2\sqrt{a}-3)}{(2\sqrt{a})^2 - 3^2} = \dfrac{4a - 6\sqrt{a}}{4a - 9}$ (với $a \ge 0$ và $a \ne \dfrac{9}{4}$).

### 8. Sai lầm trong kỹ năng biến đổi và quên điều kiện tồn tại

- **Bài toán 1.** *Tìm $x$ biết $(4 - \sqrt{17})\cdot 2x < \sqrt{3}\cdot(4 - \sqrt{17})$.*
  - *Sai lầm:* Chia hai vế cho $4 - \sqrt{17}$ nhưng giữ nguyên chiều bất đẳng thức thành $x < \dfrac{\sqrt{3}}{2}$.
  - *Cách giải đúng:* Vì $4 = \sqrt{16} < \sqrt{17}$ nên $4 - \sqrt{17} < 0$; khi chia hai vế cho số âm phải đổi chiều bất đẳng thức: $2x > \sqrt{3} \Leftrightarrow x > \dfrac{\sqrt{3}}{2}$.

- **Bài toán 2.** *Rút gọn biểu thức $\dfrac{x^2 - 3}{x + \sqrt{3}}$.*
  - *Sai lầm:* Rút gọn thành $x - \sqrt{3}$ mà không nêu điều kiện $x \ne -\sqrt{3}$.
  - *Cách giải đúng:* Với điều kiện $x \ne -\sqrt{3}$, ta có $\dfrac{x^2 - 3}{x + \sqrt{3}} = \dfrac{(x-\sqrt{3})(x+\sqrt{3})}{x+\sqrt{3}} = x - \sqrt{3}$.

- **Bài toán 3.** *Rút gọn $M = \left(\dfrac{1}{a-\sqrt{a}} + \dfrac{1}{\sqrt{a}-1}\right) : \dfrac{\sqrt{a}+1}{a - 2\sqrt{a} + 1}$ (với $a > 0$), rồi tìm giá trị nhỏ nhất của $M$.*
  - *Sai lầm:* Rút gọn được $M = \dfrac{\sqrt{a}-1}{\sqrt{a}} = 1 - \dfrac{1}{\sqrt{a}}$, rồi kết luận nhầm $\min M = 0 \Leftrightarrow a = 1$ (vi phạm điều kiện $\sqrt{a} - 1 \ne 0$ và bỏ qua trường hợp $0 < a < 1$).
  - *Cách giải đúng:* Điều kiện xác định là $a > 0$ và $a \ne 1$. Khi đó $M = \dfrac{\sqrt{a}-1}{\sqrt{a}}$.
    - Nếu $a > 1$ thì $M > 0$.
    - Nếu $0 < a < 1$ thì $M = 1 - \dfrac{1}{\sqrt{a}} < 0$ (có thể nhỏ tùy ý khi $a \to 0^+$).
    Vậy $M$ không có giá trị nhỏ nhất.

### Bài tập tự luyện

**Bài 1.** a) Tìm căn bậc hai số học của $9$ rồi suy ra căn bậc hai của chúng. b) Tìm căn bậc hai của $81$. c) So sánh $5$ và $\sqrt{21}$.

**Bài 2.** Tìm $x$, biết:
- a) $\sqrt{1+x} + \dfrac{1}{2}\sqrt{16x+16} - 6 = 0$;
- b) $\sqrt{x^2 - 4x + 4} - 3 = 0$;
- c) $\sqrt{x} < 3$;
- d) $3x - \sqrt{x+1} + 1 = 0$.

**Bài 3.** Rút gọn:
- a) $\dfrac{2}{x-1}\sqrt{\dfrac{x^2 - 2x + 1}{4x^2}}$ với $x > 0, x \ne 1$;
- b) $\sqrt{(\sqrt{a-1}+1)^2} + \sqrt{(\sqrt{a-1}-1)^2}$ với $a \ge 1$.

**Bài 4.** Trục căn thức ở mẫu:
- a) $\dfrac{\sqrt{5}}{\sqrt{5}-1}$;
- b) $\dfrac{1}{3-\sqrt{7}} - \dfrac{1}{3+\sqrt{7}}$;
- c) $\dfrac{1}{3-\sqrt{5}} - \dfrac{1}{\sqrt{5}+1}$.
