---
layout: thtt_article
title: "Dùng ẩn phụ để giải các bài toán về căn thức"
slug: "02-dung-an-phu-de-giai-cac-bai-toan-ve-can-thuc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Trần Văn Hạnh (CĐSP Quảng Ngãi)"
issue: 261
month: "03"
year: 1999
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/261/02-dung-an-phu-de-giai-cac-bai-toan-ve-can-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/261/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Dùng ẩn phụ là một phương pháp có hiệu quả trong việc giải nhiều bài toán. Sau đây là một số ví dụ sử dụng phương pháp này để giải các bài toán về căn thức.

### Bài toán 1
Rút gọn biểu thức:
$$A = \frac{2}{\sqrt{4 - 3\sqrt[4]{5} + 2\sqrt[4]{25} - \sqrt[4]{125}}}.$$

**Giải.** Đặt $a = \sqrt[4]{5}$ hay $a^4 = 5$.

Ta có:
$$\begin{aligned}
\frac{1}{a^3 - 2a^2 + 3a - 4} &= \frac{1}{(a^3 + 3a) - (2a^2 + 4)} \\
&= \frac{a^3 + 3a + 2a^2 + 4}{a^6 + 6a^4 + 9a^2 - 4a^4 - 16a^2 - 16} = \frac{a^3 + 3a + 2a^2 + 4}{-2a^2 - 6} \\
&= -\frac{(a^3 + 2a^2 + 3a + 4)(a^2 - 3)}{2(a^4 - 9)} = \frac{a^5 + 2a^4 - 2a^2 - 9a + 12}{8} \\
&= -\frac{a^2 + 2a + 1}{4} = -\left(\frac{a + 1}{2}\right)^2.
\end{aligned}$$

Vậy:
$$A = 2 \cdot \sqrt{\left(\frac{a + 1}{2}\right)^2} = a + 1 = \sqrt[4]{5} + 1.$$

*(Ghi chú biên tập: Trong phép rút gọn trên, chú ý rằng $4 - 3a + 2a^2 - a^3 = -(a^3 - 2a^2 + 3a - 4)$, do đó $\dfrac{1}{4 - 3a + 2a^2 - a^3} = \left(\dfrac{a + 1}{2}\right)^2$.)*

### Bài toán 2
Tính giá trị của biểu thức:
$$B = \left(\frac{\sqrt[4]{4} - \sqrt[4]{2}}{1 - \sqrt[4]{2}} + \frac{1 + \sqrt{2}}{\sqrt[4]{2}}\right)^2 - \frac{\sqrt{1 + \dfrac{2}{\sqrt{2}} + \dfrac{1}{2}}}{1 + \sqrt{2}}.$$

**Giải.** Đặt $\sqrt[4]{2} = a \Rightarrow a^4 = 2;\; \sqrt[4]{4} = a^2 = \sqrt{2}$.

Khi đó:
$$\begin{aligned}
B &= \left(\frac{a^2 - a}{1 - a} + \frac{1 + a^2}{a}\right)^2 - \frac{\sqrt{1 + \dfrac{2}{a^2} + \dfrac{1}{a^4}}}{1 + a^2} \\
&= \left(\frac{1 + a^2}{a} - a\right)^2 - \frac{a^2 + 1}{a^2(1 + a^2)} = \frac{1}{a^2} - \frac{1}{a^2} = 0.
\end{aligned}$$

Vậy $B = 0$.

### Bài toán 3
Hãy biểu thị $\sqrt[3]{2 + \sqrt{5}}$ trong dạng $a + b\sqrt{5}$ với $a, b$ là số hữu tỉ.

**Giải.** Giả sử $\sqrt[3]{2 + \sqrt{5}} = a + b\sqrt{5}$ với $b \ne 0$. Nếu $b = 0$ thì dẫn đến $\sqrt{5}$ là số hữu tỉ, vô lí.

Lập phương 2 vế:
$$2 + \sqrt{5} = a^3 + 3a^2b\sqrt{5} + 15ab^2 + 5b^3\sqrt{5} \Rightarrow (1 - 3a^2b - 5b^3)\sqrt{5} = a^3 + 15ab^2 - 2.$$

Biểu thức $c = 1 - 3a^2b - 5b^3$ là số hữu tỉ, nếu $c \ne 0$ thì $c\sqrt{5}$ là số vô tỉ, mâu thuẫn với vế phải là số hữu tỉ. Vậy:
$$\begin{cases} 3a^2b + 5b^3 = 1 \\ a^3 + 15ab^2 = 2 \end{cases} \Rightarrow \begin{cases} 6a^2b + 10b^3 = 2 & (1) \\ a^3 + 15ab^2 = 2. & (2) \end{cases}$$

Lấy $(2)$ trừ cho $(1)$ ta được:
$$a^3 - 6a^2b + 15ab^2 - 10b^3 = 0.$$

Do $b \ne 0$ nên chia 2 vế cho $b^3$ ta được:
$$\left(\frac{a}{b}\right)^3 - 6\left(\frac{a}{b}\right)^2 + 15\left(\frac{a}{b}\right) - 10 = 0.$$

Giải phương trình này ta được $\dfrac{a}{b} = 1 \Rightarrow a = b$ rồi thay vào hệ trên và giải ra được nghiệm $a = b = \dfrac{1}{2}$.

Vậy:
$$\sqrt[3]{2 + \sqrt{5}} = \frac{1 + \sqrt{5}}{2}.$$

### Bài toán 4
*(Đề thi học sinh giỏi toàn quốc, 1998)*

Tính giá trị của biểu thức:
$$A = (3x^3 + 8x^2 + 2)^{1998}$$
với:
$$x = \frac{\sqrt[3]{17\sqrt{5} - 38}}{\sqrt{5} + \sqrt{14 - 6\sqrt{5}}}(\sqrt{5} + 2).$$

**Giải.** Với phương pháp của bài toán 3 ta sẽ tính được:
$$\sqrt[3]{17\sqrt{5} - 38} = \sqrt{5} - 2 \quad \text{và} \quad \sqrt{14 - 6\sqrt{5}} = 3 - \sqrt{5}.$$

Khi đó:
$$x = \frac{\sqrt{5} - 2}{\sqrt{5} + 3 - \sqrt{5}}(\sqrt{5} + 2) = \frac{1}{3}$$
và:
$$3x^3 + 8x^2 + 2 = 3 \cdot \frac{1}{27} + \frac{8}{9} + 2 = 3.$$

Vậy $A = 3^{1998}$.

*(Ghi chú: Bản in có lỗi nhỏ ghi $(\sqrt{5}-2)$ ở dòng thay số $x$, thực chất theo đề bài là $(\sqrt{5}+2)$ để $(\sqrt{5}-2)(\sqrt{5}+2)=1$, cho $x = \frac{1}{3}$.)*

### Bài toán 5
Chứng minh rằng nếu:
$$\sqrt{x^2 + \sqrt[3]{x^4y^2}} + \sqrt{y^2 + \sqrt[3]{x^2y^4}} = a \tag{1}$$
thì $\sqrt[3]{x^2} + \sqrt[3]{y^2} = \sqrt[3]{a^2}$.

**Giải.** Đặt $\sqrt[3]{x^2} = b$ và $\sqrt[3]{y^2} = c \Rightarrow x^2 = b^3$ và $y^2 = c^3$. Thay $x^2, y^2$ vào $(1)$ ta được:
$$\begin{aligned}
\sqrt{b^3 + b^2c} + \sqrt{c^3 + bc^2} = a &\iff b\sqrt{b + c} + c\sqrt{b + c} = a \\
&\iff \sqrt{(b + c)^3} = a \iff b + c = \sqrt[3]{a^2},
\end{aligned}$$
hay $\sqrt[3]{x^2} + \sqrt[3]{y^2} = \sqrt[3]{a^2}$.

### Bài toán 6
Rút gọn biểu thức sau:
$$A = \sqrt[3]{6 + \sqrt{\frac{847}{27}}} + \sqrt[3]{6 - \sqrt{\frac{847}{27}}}.$$

**Giải.** Đặt:
$$u = \sqrt[3]{6 + \sqrt{\frac{847}{27}}}, \qquad v = \sqrt[3]{6 - \sqrt{\frac{847}{27}}},$$
suy ra $u^3 + v^3 = 12$ và $uv = \dfrac{5}{3}$.

Ta có $A = u + v$:
$$\begin{aligned}
&\Rightarrow A^3 = u^3 + v^3 + 3uv(u + v) = 12 + 3 \cdot \frac{5}{3} A \\
&\Rightarrow A^3 - 5A - 12 = 0 \\
&\Rightarrow (A - 3)(A^2 + 3A + 4) = 0 \Rightarrow A - 3 = 0.
\end{aligned}$$

Vậy $A = 3$.

---

## Bài tập tự luyện

Trên đây đã trình bày cách đặt ẩn phụ để giải các bài toán có chứa dấu căn. Sau đây là một số bài tập có cách giải tương tự:

1. Rút gọn các biểu thức sau:
   - a) $\sqrt[3]{10 + 6\sqrt{3}} + \sqrt[3]{10 - 6\sqrt{3}}$;
   - b) $\sqrt[3]{26 + 15\sqrt{3}} \cdot (2 - \sqrt{3}) + \sqrt[3]{9 + \sqrt{80}} + \sqrt[3]{9 - \sqrt{80}}$;
   - c) $\dfrac{\sqrt{2}}{2}\sqrt{7 + 5\sqrt[4]{5} + 3\sqrt[4]{25} + \sqrt[4]{125}}$.
2. Chứng minh rằng:
   $$\sqrt[3]{9(\sqrt[3]{2} - 1)} = 1 + \sqrt[3]{2} + \sqrt[3]{4}.$$
