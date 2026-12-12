---
layout: thtt_article
title: "Ứng dụng của định lý Viète để giải một số dạng toán liên quan đến phương trình bậc hai"
slug: "ung-dung-cua-dinh-ly-viete-giai-phuong-trinh-bac-hai"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Công Chuẩn (GV THPT chuyên Đại học Vinh, Nghệ An)"
issue: 585
month: 3
year: 2026
magazine_pages: "1–8"
pages: "1–8"
lang: vi
permalink: /thtt/585/ung-dung-cua-dinh-ly-viete-giai-phuong-trinh-bac-hai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>
Trong kì thi chọn học sinh giỏi cấp tỉnh lớp 9, kì thi tuyển sinh vào lớp 10 chuyên và không chuyên những năm gần đây thường xuất hiện bài toán khai thác ứng dụng định lí Viète của phương trình bậc hai. Để giúp các em lớp 9 ôn tập và chuẩn bị tốt cho các kì thi này, bài viết này xin giới thiệu một số dạng toán thường gặp về phương trình bậc hai sử dụng định lí Viète để giải.

Xin nhắc lại kiến thức cơ bản sau:

Số thực $$x_0$$ được gọi là nghiệm của phương trình $$ax^2 + bx + c = 0$$ ($$a \ne 0$$) nếu $$ax_0^2 + bx_0 + c = 0$$.

**Định lí Viète:** Nếu phương trình $$ax^2 + bx + c = 0$$ ($$a \ne 0$$) có hai nghiệm $$x_1, x_2$$ thì

$$\begin{cases} x_1 + x_2 = -\dfrac{b}{a} \\ x_1 x_2 = \dfrac{c}{a} \end{cases}$$

Sau đây là một số dạng toán thường gặp:

## 1. Tính giá trị biểu thức liên quan đến các nghiệm của phương trình bậc hai

### 1.1. Tính giá trị biểu thức đối xứng của các nghiệm

**Bài 1 (Đề thi tuyển sinh vào lớp 10, năm học 2021-2022, Sở GD&ĐT Nghệ An).** *Cho phương trình $$x^2 - 12x + 4 = 0$$ có hai nghiệm dương phân biệt $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức*

$$P = \frac{x_1^2 + x_2^2}{\sqrt{x_1} + \sqrt{x_2}}.$$

**Lời giải.** Theo giả thiết, PT $$x^2 - 12x + 4 = 0$$ có hai nghiệm dương phân biệt $$x_1, x_2$$. Áp dụng định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = 12 \\ x_1 x_2 = 4 \end{cases}$$

$$\Rightarrow A = x_1^2 + x_2^2 = (x_1 + x_2)^2 - 2x_1 x_2 = 12^2 - 2 \cdot 4 = 136.$$

$$B = \sqrt{x_1} + \sqrt{x_2} = \sqrt{\left(\sqrt{x_1} + \sqrt{x_2}\right)^2} = \sqrt{x_1 + x_2 + 2\sqrt{x_1 x_2}} = \sqrt{12 + 2\sqrt{4}} = 4.$$

Do đó: $$P = \dfrac{A}{B} = \dfrac{136}{4} = 34$$.

---

**Bài 2 (Đề thi tuyển sinh vào lớp 10, năm học 2022-2023, Sở GD&ĐT Nghệ An).** *Cho phương trình $$x^2 + 3x - 1 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức*

$$T = \frac{3\lvert x_1 - x_2 \rvert}{x_1^2 x_2 + x_1 x_2^2}.$$

**Lời giải.** Theo giả thiết, PT $$x^2 + 3x - 1 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$. Áp dụng định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = -3 \\ x_1 x_2 = -1 \end{cases}$$

Suy ra:

$$\begin{aligned}
A &= 3\lvert x_1 - x_2 \rvert = 3\sqrt{(x_1 - x_2)^2} = 3\sqrt{(x_1 + x_2)^2 - 4x_1 x_2} \\
  &= 3\sqrt{(-3)^2 - 4 \cdot (-1)} = 3\sqrt{13}.
\end{aligned}$$

$$B = x_1^2 x_2 + x_1 x_2^2 = x_1 x_2 (x_1 + x_2) = (-1) \cdot (-3) = 3.$$

Vậy $$T = \dfrac{A}{B} = \dfrac{3\sqrt{13}}{3} = \sqrt{13}$$.

---

**Bài 3.** *Cho phương trình $$x^2 - 3x - 1 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị các biểu thức:*

$$A = x_1^2 + x_2^2; \quad B = x_1^3 + x_2^3; \quad C = x_1^5 + x_2^5.$$

**Lời giải.** Theo giả thiết, PT $$x^2 - 3x - 1 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$. Áp dụng định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = 3 \\ x_1 x_2 = -1 \end{cases}$$

Suy ra:

$$A = x_1^2 + x_2^2 = (x_1 + x_2)^2 - 2x_1 x_2 = 3^2 - 2 \cdot (-1) = 11.$$

$$B = x_1^3 + x_2^3 = (x_1 + x_2)^3 - 3x_1 x_2 (x_1 + x_2) = 3^3 - 3 \cdot (-1) \cdot 3 = 36.$$

Do đó:

$$AB = (x_1^2 + x_2^2)(x_1^3 + x_2^3) = x_1^5 + x_2^5 + x_1^2 x_2^3 + x_1^3 x_2^2 = C + x_1^2 x_2^2 (x_1 + x_2).$$

Suy ra:

$$C = x_1^5 + x_2^5 = AB - x_1^2 x_2^2 (x_1 + x_2) = 11 \cdot 36 - (-1)^2 \cdot 3 = 393.$$

---

**Bài 4 (Đề thi tuyển sinh vào lớp 10 chuyên Toán, năm học 2025-2026, Sở GD&ĐT Ninh Thuận).** *Cho phương trình bậc hai $$x^2 - x - 1 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức*

$$S = \frac{2023}{x_1^7 + 7} + \frac{2023}{x_2^7 + 7}.$$

**Lời giải.** Theo giả thiết PT $$x^2 - x - 1 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$. Áp dụng định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = 1 \\ x_1 x_2 = -1 \end{cases}$$

Từ đó suy ra:

$$A = x_1^3 + x_2^3 = (x_1 + x_2)^3 - 3x_1 x_2 (x_1 + x_2) = 1^3 - 3 \cdot (-1) \cdot 1 = 4.$$

$$\begin{aligned}
B &= x_1^4 + x_2^4 = (x_1^2 + x_2^2)^2 - 2x_1^2 x_2^2 \\
  &= \left[(x_1 + x_2)^2 - 2x_1 x_2\right]^2 - 2x_1^2 x_2^2 \\
  &= \left[1^2 - 2 \cdot (-1)\right]^2 - 2 \cdot (-1)^2 = 7.
\end{aligned}$$

$$AB = (x_1^3 + x_2^3)(x_1^4 + x_2^4) = x_1^7 + x_2^7 + x_1^3 x_2^3 (x_1 + x_2).$$

Suy ra:

$$x_1^7 + x_2^7 = AB - x_1^3 x_2^3 (x_1 + x_2) = 4 \cdot 7 - (-1)^3 \cdot 1 = 29.$$

Vậy:

$$\begin{aligned}
S &= \frac{2023}{x_1^7 + 7} + \frac{2023}{x_2^7 + 7} = \frac{2023(x_1^7 + x_2^7) + 14 \cdot 2023}{x_1^7 x_2^7 + 7(x_1^7 + x_2^7) + 49} \\
  &= \frac{2023 \cdot 29 + 14 \cdot 2023}{(-1)^7 + 7 \cdot 29 + 49} = \frac{86989}{251}.
\end{aligned}$$

---

**Bài 5.** *Cho phương trình bậc hai $$x^2 - 7x + 1 = 0$$ có hai nghiệm dương phân biệt $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức*

$$A = \frac{1}{\sqrt{x_1^2 - 6x_1 + 2}} + \frac{1}{\sqrt{x_2^2 - 6x_2 + 2}}.$$

**Lời giải.** Theo giả thiết, PT bậc hai đã cho có hai nghiệm dương phân biệt $$x_1, x_2$$. Áp dụng định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = 7 \\ x_1 x_2 = 1 \end{cases}$$

Do $$x_1$$ là nghiệm của PT $$x^2 - 7x + 1 = 0$$ nên $$x_1^2 - 7x_1 + 1 = 0$$ hay $$x_1^2 - 6x_1 + 2 = x_1 + 1$$.

Tương tự ta có: $$x_2^2 - 6x_2 + 2 = x_2 + 1$$. Do đó:

$$\begin{aligned}
A &= \frac{1}{\sqrt{x_1 + 1}} + \frac{1}{\sqrt{x_2 + 1}} = \sqrt{\left(\frac{1}{\sqrt{x_1 + 1}} + \frac{1}{\sqrt{x_2 + 1}}\right)^2} \\
  &= \sqrt{\frac{1}{x_1 + 1} + \frac{1}{x_2 + 1} + \frac{2}{\sqrt{(x_1 + 1)(x_2 + 1)}}} \\
  &= \sqrt{\frac{x_1 + x_2 + 2}{x_1 x_2 + x_1 + x_2 + 1} + \frac{2}{\sqrt{x_1 x_2 + x_1 + x_2 + 1}}} \\
  &= \sqrt{\frac{7 + 2}{1 + 7 + 1} + \frac{2}{\sqrt{1 + 7 + 1}}} = \frac{\sqrt{15}}{3}.
\end{aligned}$$

### 1.2. Tính giá trị biểu thức không đối xứng của các nghiệm

Với dạng toán này, ta vừa sử dụng định lí Viète, vừa khai thác thêm giả thiết nghiệm của phương trình bậc hai tìm cách biến đổi biểu thức về dạng đối xứng của các nghiệm để tính. Sau đây là một số ví dụ minh họa:

**Bài 6.** *Biết phương trình $$x^2 - 3x + 1 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức*

$$P = \frac{\lvert x_1^2 - 3x_2 + 1 \rvert}{x_1 \sqrt{x_1} + \sqrt{7x_2 - x_1}}.$$

**Lời giải.** Theo giả thiết, PT $$x^2 - 3x + 1 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$. Áp dụng định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = 3 \\ x_1 x_2 = 1 \end{cases}$$

Do $$x_1$$ là nghiệm của PT $$x^2 - 3x + 1 = 0$$ nên $$x_1^2 - 3x_1 + 1 = 0$$ hay $$x_1^2 = 3x_1 - 1$$. Từ đó suy ra:

$$\begin{aligned}
A &= \lvert x_1^2 - 3x_2 + 1 \rvert = \lvert 3x_1 - 1 - 3x_2 + 1 \rvert = 3\lvert x_1 - x_2 \rvert \\
  &= 3\sqrt{(x_1 - x_2)^2} = 3\sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = 3\sqrt{3^2 - 4} = 3\sqrt{5}.
\end{aligned}$$

$$\begin{aligned}
B &= x_1 \sqrt{x_1} + \sqrt{7x_2 - x_1} = \sqrt{x_1^3} + \sqrt{7x_2 - (3 - x_2)} \\
  &= \sqrt{x_1(3x_1 - 1)} + \sqrt{8x_2 - 3} = \sqrt{3x_1^2 - x_1} + \sqrt{8x_2 - 3} \\
  &= \sqrt{3(3x_1 - 1) - x_1} + \sqrt{8x_2 - 3} = \sqrt{8x_1 - 3} + \sqrt{8x_2 - 3}.
\end{aligned}$$

Suy ra:

$$\begin{aligned}
B^2 &= 8(x_1 + x_2) - 6 + 2\sqrt{(8x_1 - 3)(8x_2 - 3)} \\
    &= 8(x_1 + x_2) - 6 + 2\sqrt{64x_1 x_2 - 24(x_1 + x_2) + 9} \\
    &= 8 \cdot 3 - 6 + 2\sqrt{64 \cdot 1 - 24 \cdot 3 + 9} = 20.
\end{aligned}$$

Suy ra $$B = 2\sqrt{5}$$ (vì $$B > 0$$). Vậy $$P = \dfrac{A}{B} = \dfrac{3\sqrt{5}}{2\sqrt{5}} = \dfrac{3}{2}$$.

---

**Bài 7.** *Cho phương trình $$x^2 + 4x - 3 = 0$$ có hai nghiệm $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức $$A = \lvert x_1 - x_2 \rvert - x_1(3x_1 + 12)$$.*

**Lời giải.** Do phương trình $$x^2 + 4x - 3 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$, áp dụng định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = -4 \\ x_1 x_2 = -3 \end{cases}$$

Do $$x_1$$ là nghiệm của PT bậc hai đã cho nên $$x_1^2 + 4x_1 - 3 = 0$$ hay $$x_1^2 + 4x_1 = 3$$.

Suy ra:

$$\begin{aligned}
A &= \lvert x_1 - x_2 \rvert - x_1(3x_1 + 12) \\
  &= \sqrt{(x_1 - x_2)^2} - 3(x_1^2 + 4x_1) \\
  &= \sqrt{(x_1 + x_2)^2 - 4x_1 x_2} - 3 \cdot 3 \\
  &= \sqrt{(-4)^2 - 4 \cdot (-3)} - 9 = 2\sqrt{7} - 9.
\end{aligned}$$

---

**Bài 8 (Đề thi tuyển sinh vào lớp 10, năm học 2025-2026, Sở GD&ĐT Nghệ An).** *Cho phương trình $$x^2 - 3x + 1 = 0$$ có hai nghiệm dương $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức*

$$P = \frac{\lvert 7x_2 - 3x_1^2 \rvert}{x_1^2 + x_2^2 + x_1 x_2}.$$

**Lời giải.** Do PT $$x^2 - 3x + 1 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$, áp dụng định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = 3 \\ x_1 x_2 = 1 \end{cases}$$

Do $$x_1$$ là nghiệm của PT $$x^2 - 3x + 1 = 0$$ nên $$x_1^2 - 3x_1 + 1 = 0$$ hay $$x_1^2 = 3x_1 - 1$$. Suy ra:

$$\begin{aligned}
A &= \lvert 7x_2 - 3x_1^2 \rvert = \lvert 7x_2 - 3(3x_1 - 1) \rvert \\
  &= \lvert 7x_2 - 9x_1 + 3 \rvert = \lvert 7x_2 + 3 - x_1 - 8x_1 \rvert \\
  &= \lvert 8x_2 - 8x_1 \rvert = 8\sqrt{(x_1 - x_2)^2} \\
  &= 8\sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = 8\sqrt{3^2 - 4} = 8\sqrt{5}.
\end{aligned}$$

$$B = x_1^2 + x_2^2 + x_1 x_2 = (x_1 + x_2)^2 - x_1 x_2 = 3^2 - 1 = 8.$$

Vậy $$P = \dfrac{A}{B} = \dfrac{8\sqrt{5}}{8} = \sqrt{5}$$.

---

**Bài 9 (Đề thi tuyển sinh vào lớp 10, năm học 2025-2026, Sở GD&ĐT Hải Dương).** *Cho phương trình $$2x^2 - 10x + 3 = 0$$ có hai nghiệm $$x_1, x_2$$ với $$x_1 > x_2$$. Không giải phương trình, hãy tính giá trị biểu thức*

$$T = \frac{\sqrt{24x_1 - 5} + 2x_2 + 2026}{25 - 2x_1 - 8x_2}.$$

**Lời giải.** Do PT đã cho có hai nghiệm $$x_1, x_2$$, áp dụng định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = 5 \\ x_1 x_2 = \dfrac{3}{2} \end{cases}$$

Suy ra $$x_1 > 0, x_2 > 0$$. Do $$x_1$$ là nghiệm của PT bậc hai nên $$4x_1^2 - 20x_1 + 6 = 0$$ hay $$4x_1^2 + 4x_1 + 1 = 24x_1 - 5$$ hay $$(2x_1 + 1)^2 = 24x_1 - 5$$.

Suy ra:

$$\begin{aligned}
A &= \sqrt{24x_1 - 5} + 2x_2 + 2026 \\
  &= \sqrt{(2x_1 + 1)^2} + 2x_2 + 2026 = 2(x_1 + x_2) + 2027 \\
  &= 2 \cdot 5 + 2027 = 2037.
\end{aligned}$$

$$\begin{aligned}
B &= 25 - 2x_1 - 8x_2 = 5(5 - x_2) - 2x_1 - 3x_2 \\
  &= 5x_1 - 2x_1 - 3x_2 = 3(x_1 - x_2) = 3\sqrt{(x_1 - x_2)^2} \\
  &= 3\sqrt{(x_1 + x_2)^2 - 4x_1 x_2} = 3\sqrt{5^2 - 4 \cdot \frac{3}{2}} = 3\sqrt{19}.
\end{aligned}$$

Vậy $$T = \dfrac{A}{B} = \dfrac{2037}{3\sqrt{19}} = \dfrac{679\sqrt{19}}{19}$$.

---

**Bài 10 (Đề thi tuyển sinh vào lớp 10, năm học 2025-2026, Sở GD&ĐT Nam Định).** *Cho phương trình $$x^2 + 9x + 2 = 0$$ có hai nghiệm âm phân biệt $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức $$M = \sqrt{-13x_1 + 2} - x_2$$.*

**Lời giải.** Do PT $$x^2 + 9x + 2 = 0$$ có hai nghiệm $$x_1, x_2$$, áp dụng định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = -9 \\ x_1 x_2 = 2 \end{cases}$$

Lại do $$x_1$$ là nghiệm của PT bậc hai nên $$x_1^2 + 9x_1 + 2 = 0$$ hay $$x_1^2 - 4x_1 + 4 = -13x_1 + 2$$ hay $$(x_1 - 2)^2 = -13x_1 + 2$$.

Suy ra:

$$M = \sqrt{-13x_1 + 2} - x_2 = \sqrt{(x_1 - 2)^2} - x_2 = 2 - (x_1 + x_2) = 2 - (-9) = 11.$$

### 1.3. Nhận biết hai số thực cho trước là hai nghiệm của một phương trình bậc hai, sau đó sử dụng định lí Viète để giải quyết yêu cầu bài toán

**Bài 11 (Đề thi tuyển sinh vào lớp 10 chuyên, năm học 2025-2026, Sở GD&ĐT Phú Yên).** *Biết $$a$$ và $$b$$ là các số thực thỏa mãn điều kiện $$2a^2 + 6a + 3 = 0$$, $$3b^2 + 6b + 2 = 0$$ và $$ab \ne 1$$. Không tính giá trị $$a$$ và $$b$$, hãy tính giá trị biểu thức*

$$P = \frac{6075b^3}{20ab^2 + (ab + 1)^3}.$$

**Lời giải.** Vì số thực $$a$$ thỏa mãn $$2a^2 + 6a + 3 = 0$$ nên $$a$$ là một nghiệm của PT

$$2x^2 + 6x + 3 = 0 \quad (1).$$

Vì số thực $$b$$ thỏa mãn $$3b^2 + 6b + 2 = 0$$, suy ra $$b \ne 0$$. Do đó ta có $$2\left(\dfrac{1}{b}\right)^2 + 6\left(\dfrac{1}{b}\right) + 3 = 0$$ hay $$\dfrac{1}{b}$$ là một nghiệm của PT $(1)$. Lại do $$ab \ne 1$$ hay $$a \ne \dfrac{1}{b}$$ nên $$a, \dfrac{1}{b}$$ là hai nghiệm của PT $(1)$.

Áp dụng định lí Viète ta có:

$$\begin{cases} a + \dfrac{1}{b} = -3 \\ a \cdot \dfrac{1}{b} = \dfrac{3}{2} \end{cases}$$

Suy ra:

$$P = \frac{6075b^3}{20ab^2 + (ab + 1)^3} = \frac{6075}{20 \cdot \dfrac{a}{b} + \left(a + \dfrac{1}{b}\right)^3} = \frac{6075}{20 \cdot \dfrac{3}{2} + (-3)^3} = 2025.$$

---

**Bài 12.** *Tính giá trị biểu thức*

$$P = (2 - \sqrt{3})^7 + (2 + \sqrt{3})^7.$$

**Lời giải.** Đặt $$x_1 = 2 - \sqrt{3}$$, $$x_2 = 2 + \sqrt{3}$$. Ta có

$$\begin{cases} x_1 + x_2 = 4 \\ x_1 x_2 = 1 \end{cases}$$

suy ra $$x_1, x_2$$ là hai nghiệm của PT $$x^2 - 4x + 1 = 0$$. Bài toán được phát biểu lại: Cho $$x_1, x_2$$ là hai nghiệm của phương trình $$x^2 - 4x + 1 = 0$$. Hãy tính giá trị biểu thức $$P = x_1^7 + x_2^7$$.

Giải tương tự bài 4, ta được kết quả $$P = 10084$$.

## 2. Tìm tham số $$m$$ để các nghiệm của phương trình bậc hai thỏa mãn điều kiện cho trước

### 2.1. Tìm tham số $$m$$ để phương trình bậc hai có hai nghiệm thỏa mãn đẳng thức đối xứng của các nghiệm

**Bài 13 (Đề thi tuyển sinh vào lớp 10 chuyên Toán, năm học 2025-2026, Sở GD&ĐT Tuyên Quang).** *Cho phương trình $$x^2 - (m + 1)x + m - 4 = 0$$ ($$m$$ là tham số). Tìm tất cả các giá trị của $$m$$ để phương trình có hai nghiệm phân biệt $$x_1, x_2$$ thỏa mãn*

$$(x_1^2 - mx_1 + m)(x_2^2 - mx_2 + m) = 2.$$

**Lời giải.** Điều kiện để PT có hai nghiệm phân biệt $$x_1, x_2$$ là:

$$\Delta = (m + 1)^2 - 4(m - 4) = m^2 - 2m + 17 = (m - 1)^2 + 16 > 0 \text{ đúng với } \forall m.$$

Vì $$x_1$$ là nghiệm của PT đã cho nên $$x_1^2 - (m + 1)x_1 + m - 4 = 0$$ hay $$x_1^2 - mx_1 + m = x_1 + 4$$.

Tương tự ta có: $$x_2^2 - mx_2 + m = x_2 + 4$$.

Từ giả thiết bài toán ta được $$(x_1 + 4)(x_2 + 4) = 2$$ hay $$x_1 x_2 + 4(x_1 + x_2) + 14 = 0$$.

Theo định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = m + 1 \\ x_1 x_2 = m - 4 \end{cases}$$

Suy ra $$m - 4 + 4(m + 1) + 14 = 0$$ hay $$5m + 14 = 0$$. Giải phương trình này ta được $$m = \dfrac{-14}{5}$$.

Vậy giá trị cần tìm là $$m = \dfrac{-14}{5}$$.

---

**Bài 14 (Đề thi tuyển sinh vào lớp 10, trường PTNK, TP. Hồ Chí Minh, năm học 2025-2026, hệ không chuyên).** *Tìm $$m$$ để phương trình $$2x^2 - 2x - m = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$ thỏa mãn*

$$\sqrt{m + 2x_1 - x_1^2} + \sqrt{m + 2x_2 - x_2^2} = 2.$$

**Lời giải.** Điều kiện để PT có hai nghiệm phân biệt $$x_1, x_2$$ là $$\Delta' = 1 + 2m > 0$$ hay $$m > -\dfrac{1}{2}$$.

Vì $$x_1$$ là nghiệm của PT bậc hai đã cho nên $$2x_1^2 - 2x_1 - m = 0$$ hay $$m + 2x_1 - x_1^2 = x_1^2$$.

Tương tự ta có: $$m + 2x_2 - x_2^2 = x_2^2$$.

Do đó từ giả thiết bài toán ta được:

$$\lvert x_1 \rvert + \lvert x_2 \rvert = 2 \text{ hay } x_1^2 + x_2^2 + 2\lvert x_1 x_2 \rvert = 4 \text{ hay } (x_1 + x_2)^2 - 2x_1 x_2 + 2\lvert x_1 x_2 \rvert = 4.$$

Theo định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = 1 \\ x_1 x_2 = \dfrac{-m}{2} \end{cases}$$

Suy ra $$1 + m + \lvert m \rvert = 4$$ hay $$m + \lvert m \rvert = 3$$. Giải phương trình này ta được $$m = \dfrac{3}{2}$$. Đối chiếu với điều kiện ta được giá trị cần tìm là $$m = \dfrac{3}{2}$$.

---

**Bài 15 (Đề thi tuyển sinh vào lớp 10 chuyên Toán, năm học 2025-2026, Sở GD&ĐT Bình Dương).** *Cho phương trình $$8x^2 - 8x + m^2 + 1 = 0$$ ($$m$$ là tham số). Tìm tất cả các giá trị của $$m$$ để phương trình có hai nghiệm $$x_1, x_2$$ thỏa mãn*

$$x_1^4 - x_2^4 = x_1^3 - x_2^3.$$

**Lời giải.** Điều kiện để PT có hai nghiệm $$x_1, x_2$$ là:

$$\Delta' = 16 - 8(m^2 + 1) = 8(1 - m^2) \ge 0 \text{ hay } -1 \le m \le 1.$$

Áp dụng định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = 1 > 0 \\ x_1 x_2 = \dfrac{m^2 + 1}{8} > 0 \end{cases}$$

Suy ra $$x_1 > 0, x_2 > 0$$. Giả thiết bài toán được viết lại

$$8(x_1^4 - x_1^3) = 8(x_2^4 - x_2^3) \quad (1).$$

Vì $$x_1$$ là nghiệm của PT đã cho nên $$8x_1^2 - 8x_1 + m^2 + 1 = 0$$ hay $$8(x_1^4 - x_1^3) = -(m^2 + 1)x_1^2$$.

Tương tự ta có: $$8(x_2^4 - x_2^3) = -(m^2 + 1)x_2^2$$.

Do đó từ $(1)$ ta được $$-(m^2 + 1)x_1^2 = -(m^2 + 1)x_2^2$$ hay $$x_1^2 = x_2^2$$ hay $$x_1 = x_2$$. Suy ra $$\Delta' = 8(1 - m^2) = 0$$ hay $$m = -1$$ hoặc $$m = 1$$.

Vậy các trị $$m$$ cần tìm là $$m = -1, m = 1$$.

### 2.2. Tìm tham số $$m$$ để phương trình bậc hai có hai nghiệm thỏa mãn đẳng thức không đối xứng của các nghiệm

**Bài 16.** *Tìm $$m$$ để phương trình $$x^2 - (m + 2)x + 2m = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$ sao cho $$x_1^2 + (m + 2)x_2 = 12$$.*

**Lời giải.** Điều kiện để PT có hai nghiệm phân biệt $$x_1, x_2$$ là: $$\Delta = (m + 2)^2 - 8m = (m - 2)^2 > 0$$ hay $$m \ne 2$$.

Vì $$x_1$$ là nghiệm của PT đã cho nên $$x_1^2 - (m + 2)x_1 + 2m = 0$$ hay $$x_1^2 = (m + 2)x_1 - 2m$$.

Do đó từ giả thiết bài toán ta được:

$$(m + 2)x_1 - 2m + (m + 2)x_2 = 12 \text{ hay } (m + 2)(x_1 + x_2) - 2m - 12 = 0.$$

Theo định lí Viète ta có: $$x_1 + x_2 = m + 2$$. Suy ra:

$$(m + 2)^2 - 2m - 12 = 0 \text{ hay } m^2 + 2m - 8 = 0.$$

Giải PT này ta được $$m = 2, m = -4$$. Đối chiếu với điều kiện bài toán ta được giá trị cần tìm $$m = -4$$.

---

**Bài 17 (Đề thi tuyển sinh vào lớp 10 chuyên Toán, năm học 2025-2026, Sở GD&ĐT Ninh Bình).** *Cho phương trình $$x^2 - 6mx + 18m - 9 = 0$$ ($$m$$ là tham số). Tìm tất cả các giá trị của $$m$$ để phương trình có hai nghiệm phân biệt $$x_1, x_2$$ thỏa mãn*

$$(x_1^2 - 4mx_1 + 18m - 6)(2mx_2 + 3) = 2m + 9.$$

**Lời giải.** Điều kiện để PT có hai nghiệm phân biệt $$x_1, x_2$$ là

$$\Delta' = 9m^2 - 18m + 9 = 9(m - 1)^2 > 0 \text{ hay } m \ne 1.$$

Vì $$x_1$$ là nghiệm của PT đã cho nên $$x_1^2 - 6mx_1 + 18m - 9 = 0$$ hay $$x_1^2 - 4mx_1 + 18m - 6 = 2mx_1 + 3$$.

Do đó từ giả thiết bài toán ta được:

$$(2mx_1 + 3)(2mx_2 + 3) = 2m + 9 \text{ hay } 4m^2 x_1 x_2 + 6m(x_1 + x_2) - 2m = 0.$$

Theo định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = 6m \\ x_1 x_2 = 18m - 9 \end{cases}$$

Suy ra: $$4m^2(18m - 9) + 36m^2 - 2m = 0$$ hay $$2m(36m^2 - 1) = 0$$.

Giải PT ta được: $$m = -\dfrac{1}{6}$$, $$m = 0$$, $$m = \dfrac{1}{6}$$. Đối chiếu với điều kiện ta được các giá trị cần tìm

$$m = -\frac{1}{6}, \quad m = 0, \quad m = \frac{1}{6}.$$

---

**Bài 18 (Đề minh họa thi tuyển sinh vào lớp 10, trường PTNK, TP. Hồ Chí Minh, năm học 2025-2026).** *Cho phương trình $$(m + 1)x^2 - 2(m + 2)x + m - 3 = 0$$ ($$m$$ là tham số). Tìm $$m \ne -1$$ để phương trình có hai nghiệm phân biệt $$x_1, x_2$$ thỏa mãn*

$$(2x_1 - 1)\left[(m + 1)x_2^2 - 2mx_2 + m - 5\right] = 10.$$

**Lời giải.** Vì $$m \ne -1$$ nên PT đã cho là PT bậc hai. Điều kiện để PT có hai nghiệm phân biệt $$x_1, x_2$$ là

$$\Delta' = (m + 2)^2 - (m + 1)(m - 3) = 6m + 7 > 0 \text{ hay } m > \frac{-7}{6}.$$

Vì $$x_2$$ là nghiệm của PT đã cho nên $$(m + 1)x_2^2 - 2(m + 2)x_2 + m - 3 = 0$$ hay $$(m + 1)x_2^2 - 2mx_2 + m - 5 = 2(2x_2 - 1)$$.

Từ giả thiết bài toán ta được:

$$(2x_1 - 1)(2x_2 - 1) = 5 \text{ hay } 2x_1 x_2 - (x_1 + x_2) - 2 = 0.$$

Theo định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = \dfrac{2(m + 2)}{m + 1} \\ x_1 x_2 = \dfrac{m - 3}{m + 1} \end{cases}$$

Suy ra:

$$\frac{2(m - 3)}{m + 1} - \frac{2(m + 2)}{m + 1} - 2 = 0 \text{ hay } \frac{-5}{m + 1} - 1 = 0,$$

suy ra $$m = -6$$ (không thỏa mãn). Vậy không tìm được giá trị $$m$$ thỏa mãn yêu cầu bài toán.

## 3. Tìm tham số $$m$$ để biểu thức liên quan đến các nghiệm của phương trình bậc hai đạt giá trị lớn nhất, giá trị nhỏ nhất

**Bài 19 (Đề thi tuyển sinh vào lớp 10, năm học 2025-2026, Sở GD&ĐT Cao Bằng).** *Cho phương trình $$x^2 - mx - 3 = 0$$ (với $$m$$ là tham số). Tìm $$m$$ để phương trình có hai nghiệm phân biệt $$x_1, x_2$$ sao cho*

$$H = \frac{2(x_1 + x_2) + 5}{x_2^2 + mx_1 - x_1 x_2}$$

*đạt giá trị lớn nhất.*

**Lời giải.** Điều kiện để PT có hai nghiệm phân biệt $$x_1, x_2$$ là $$\Delta' = m^2 + 12 > 0$$ đúng với mọi $$m$$ (đây là $$\Delta = m^2 + 12 > 0$$).

Vì $$x_2$$ là nghiệm của PT $$x^2 - mx - 3 = 0$$ nên $$x_2^2 - mx_2 - 3 = 0$$ hay $$x_2^2 = mx_2 + 3$$. Do đó biểu thức $$H$$ được viết lại là:

$$H = \frac{2(x_1 + x_2) + 5}{m(x_1 + x_2) - x_1 x_2 + 3}.$$

Theo định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = m \\ x_1 x_2 = -3 \end{cases}$$

Suy ra:

$$H = \frac{2m + 5}{m^2 + 6} = 1 - \frac{m^2 - 2m + 1}{m^2 + 6} = 1 - \frac{(m - 1)^2}{m^2 + 6} \le 1, \; \forall m.$$

Dấu bằng xảy ra khi $$m = 1$$. Vậy $$H$$ đạt giá trị lớn nhất khi $$m = 1$$.

---

**Bài 20.** *Cho phương trình $$x^2 - (m + 2)x - 1 = 0$$ (với $$m$$ là tham số). Tìm $$m$$ để phương trình có hai nghiệm phân biệt $$x_1, x_2$$ sao cho $$P = \lvert x_2^2 - mx_2 - 2x_1 - 1 \rvert$$ đạt giá trị nhỏ nhất.*

**Lời giải.** Điều kiện để PT có hai nghiệm phân biệt $$x_1, x_2$$ là $$\Delta = (m + 2)^2 + 4 > 0$$, đúng với mọi $$m$$.

Vì $$x_2$$ là nghiệm của PT đã cho nên $$x_2^2 - (m + 2)x_2 - 1 = 0$$ hay $$x_2^2 - mx_2 = 2x_2 + 1$$.

Do đó biểu thức $$P$$ được viết lại là

$$P = \lvert 2x_2 + 1 - 2x_1 - 1 \rvert = 2\lvert x_2 - x_1 \rvert = 2\sqrt{(x_2 - x_1)^2} = 2\sqrt{(x_1 + x_2)^2 - 4x_1 x_2}.$$

Theo định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = m + 2 \\ x_1 x_2 = -1 \end{cases}$$

Suy ra $$P = 2\sqrt{(m + 2)^2 + 4} \ge 4, \; \forall m$$. Dấu bằng xảy ra khi $$m = -2$$.

Vậy $$P$$ đạt giá trị nhỏ nhất khi $$m = -2$$.

---

**Bài 21.** *Tìm điều kiện của $$m$$ để phương trình $$5x^2 - 2x - m = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$ sao cho biểu thức*

$$T = \sqrt{m + 2x_1 - x_1^2} + \sqrt{m + 2x_2 - x_2^2}$$

*đạt giá trị nhỏ nhất.*

**Lời giải.** Điều kiện để PT có hai nghiệm phân biệt $$x_1, x_2$$ là $$\Delta' = 1 + 5m > 0$$ hay $$m > -\dfrac{1}{5}$$.

Vì $$x_1$$ là nghiệm của PT đã cho nên $$5x_1^2 - 2x_1 - m = 0$$ hay $$m + 2x_1 - x_1^2 = 4x_1^2$$.

Tương tự ta có: $$m + 2x_2 - x_2^2 = 4x_2^2$$. Do đó biểu thức $$T$$ được viết lại là:

$$\begin{aligned}
T &= 2\lvert x_1 \rvert + 2\lvert x_2 \rvert = 2\left(\lvert x_1 \rvert + \lvert x_2 \rvert\right) \\
  &= 2\sqrt{\left(\lvert x_1 \rvert + \lvert x_2 \rvert\right)^2} = 2\sqrt{x_1^2 + x_2^2 + 2\lvert x_1 x_2 \rvert} \\
  &= 2\sqrt{(x_1 + x_2)^2 - 2x_1 x_2 + 2\lvert x_1 x_2 \rvert}.
\end{aligned}$$

Theo định lí Viète ta có:

$$\begin{cases} x_1 + x_2 = \dfrac{2}{5} \\ x_1 x_2 = -\dfrac{m}{5} \end{cases}$$

Suy ra:

$$T = 2\sqrt{\frac{4}{25} + \frac{2}{5}(\lvert m \rvert + m)} \ge 2\sqrt{\frac{4}{25} + \frac{2}{5}(-m + m)} = \frac{4}{5}, \; \forall m.$$

Dấu bằng xảy ra khi $$m \le 0$$. Kết hợp với điều kiện, suy ra $$T$$ đạt giá trị nhỏ nhất khi $$-\dfrac{1}{5} < m \le 0$$.

## 4. Một số bài tập tự luyện

**Bài 1.** Cho phương trình $$x^2 + 2x - 1 = 0$$ có hai nghiệm $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức $$M = \left(\dfrac{x_1^3}{x_2^4} + \dfrac{x_2^3}{x_1^4}\right)^2$$. *(Đề thi chọn học sinh giỏi cấp tỉnh lớp 9, năm học 2024-2025, Sở GD&ĐT Vĩnh Long)*

**Bài 2.** Biết phương trình bậc hai $$x^2 + 8x - 6 = 0$$ có hai nghiệm $$x_1, x_2$$. Tìm tất cả các giá trị của $$m$$ thỏa mãn $$\dfrac{70 - mx_1^2}{x_2} = x_1 + mx_2$$. *(Đề thi tuyển sinh vào lớp 10, năm học 2025-2026, Sở GD&ĐT Hà Nội)*

**Bài 3.** Cho phương trình $$x^2 - 5x + 3 = 0$$ có hai nghiệm $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức $$M = \dfrac{5x_1 + 3}{x_2} - \dfrac{2x_2^2 - 5}{x_1}$$.

**Bài 4.** Cho phương trình $$x^2 - x - 1 = 0$$ có hai nghiệm $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức $$P = \left(\dfrac{x_1 - 1}{x_1} + \dfrac{1}{x_2 + 1}\right)\left(\dfrac{1}{x_1} + \dfrac{1}{x_2}\right)$$. *(Đề thi tuyển sinh vào lớp 10, năm học 2024-2025, Sở GD&ĐT Nghệ An)*

**Bài 5.** Cho phương trình $$x^2 - 4x + 2 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$ và $$x_1 > x_2$$. Không giải phương trình, hãy tính giá trị biểu thức $$M = \dfrac{x_1^2 + 3x_2}{x_1^3 + 14x_2 + 3}$$.

**Bài 6.** Cho phương trình $$2x^2 + 5x - 2 = 0$$ có hai nghiệm $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức $$A = \left\lvert \lvert x_1 - 2 \rvert - \sqrt{x_2 + 1} \right\rvert$$.

**Bài 7.** Cho phương trình $$x^2 - 6x + 3 = 0$$ có hai nghiệm $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức $$A = \dfrac{\sqrt{x_1 + 1} + \sqrt{x_2 + 1}}{x_1^2 + 6x_2 - 5}$$.

**Bài 8.** Cho phương trình $$x^2 - 7x + 2 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức $$T = \sqrt{x_1^2 + 2x_1 + 1} + \sqrt{2x_2^2 - x_2 + 11}$$. *(Đề thi tuyển sinh vào lớp 10, năm học 2025-2026, Sở GD&ĐT Hà Nam)*

**Bài 9.** Cho phương trình $$x^2 - 5x + 2 = 0$$ có hai nghiệm $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức $$A = \sqrt{16x_1^2 + 8x_1 x_2 + 5x_2 - 2} + 3x_2$$. *(Đề thi tuyển sinh vào lớp 10, năm học 2025-2026, Sở GD&ĐT Lào Cai)*

**Bài 10.** Cho phương trình $$x^2 - 3x + 1 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$. Không giải phương trình, hãy tính giá trị biểu thức $$P = \dfrac{2}{x_2 - 1} + \dfrac{x_2}{x_1 - 1}$$. *(Đề thi tuyển sinh vào lớp 10, năm học 2025-2026, Sở GD&ĐT Huế)*

**Bài 11.** Cho $$m > 4$$. Chứng minh rằng phương trình $$x^2 - mx + 4 = 0$$ có hai nghiệm phân biệt $$x_1, x_2$$ thỏa mãn $$x_1^5 x_2 + 4(mx_2 - 4)^2 = 4m^4 - 64m^2 + 128$$.

**Bài 12.** Cho phương trình $$x^2 - 2(m - 1)x + 2m - 5 = 0$$ (với $$m$$ là tham số).
a) Tìm tất cả các giá trị của $$m$$ để phương trình có hai nghiệm trái dấu.
b) Tìm tất cả các giá trị của $$m$$ để phương trình có hai nghiệm phân biệt $$x_1, x_2$$ sao cho $$(x_2^2 - 2mx_2 + 2m)(2x_1 - 5) = 2024$$. *(Đề thi tuyển sinh vào lớp 10, trường THPT chuyên Lê Hồng Phong, Nam Định, năm học 2024-2025, vòng 1)*

**Bài 13.** Tìm tất cả các giá trị của tham số $$m$$ sao cho phương trình $$x^2 - 2mx - 4m - 5 = 0$$ có hai nghiệm $$x_1, x_2$$ thỏa mãn $$x_1^2 - 2(m - 1)x_1 + 2x_2 - 4m = 5 + 2x_1 x_2$$.

**Bài 14.** Trong mặt phẳng tọa độ $$Oxy$$, cho đường thẳng $$(d): y = x + m$$ (với $$m$$ là tham số) và parabol $$(P): y = 2x^2$$. Tìm tất cả các giá trị của $$m$$ sao cho đường thẳng $$(d)$$ cắt parabol $$(P)$$ tại hai điểm phân biệt có hoành độ $$x_1, x_2$$ thỏa mãn $$(2x_1^2 - x_2 - m)^2 + (2x_2^2 - x_1 - m)^2 = 4$$. *(Đề thi tuyển sinh vào lớp 10 chuyên, năm học 2025-2026, Sở GD&ĐT Hưng Yên)*

**Bài 15.** Tìm $$m$$ để cho phương trình $$2x^2 + 2mx + m^2 - 2 = 0$$ có hai nghiệm $$x_1, x_2$$ sao cho biểu thức $$A = \lvert 2x_1 x_2 + x_1 + x_2 - 4 \rvert$$ đạt giá trị lớn nhất.

**Bài 16.** Cho phương trình $$ax^2 + bx + c = 0$$ ($$a \ne 0$$) có hai nghiệm $$x_1, x_2$$ thuộc đoạn $[0; 2]$. Tìm giá trị lớn nhất của biểu thức $$P = \dfrac{8a^2 - 6ab + b^2}{4a^2 - 2ab + ac}$$.

**Bài 17.** Cho $$p$$ là số tự nhiên khác $0$. Gọi $$x_1, x_2$$ là hai nghiệm của phương trình $$x^2 + 5px - 1 = 0$$; $$x_3, x_4$$ là hai nghiệm của phương trình $$x^2 + 4px - 1 = 0$$. Chứng minh rằng tích $$(x_1 - x_3)(x_2 - x_3)(x_1 + x_4)(x_2 + x_4)$$ là một số chính phương.

**Bài 18.** Biết $$a, b$$ là hai nghiệm thực của phương trình $$x^2 - 4x + c = 0$$ và $$-a$$ là một nghiệm của phương trình $$11x^2 - x + 2c = 0$$ với $$c$$ là số thực khác không. Tính giá trị biểu thức $$a^{2025} + b^{2025} + c^{2025}$$. *(Đề thi tuyển sinh vào lớp 10 chuyên, năm học 2025-2026, Sở GD&ĐT TP. Hồ Chí Minh)*

**Bài 19.** Tìm tất cả các giá trị $$m$$ nguyên để phương trình $$x^2 - 2(m - 3)x + m^2 - 4m - 6 = 0$$ ($$m$$ là tham số) có hai nghiệm $$x_1, x_2$$ sao cho $$P = \dfrac{x_1^2 + x_2^2 - 4}{x_1 + x_2}$$ nhận giá trị nguyên. *(Đề thi tuyển sinh vào lớp 10 THPT chuyên Hùng Vương, Phú Thọ, năm học 2025-2026)*

**Bài 20.** Biết $$a, b$$ là hai nghiệm của phương trình $$x^2 + px + 1 = 0$$; $$c, d$$ là hai nghiệm của phương trình $$x^2 + qx + 2 = 0$$. Chứng minh rằng $$(b - c)(b - a) = pq - 6$$.
