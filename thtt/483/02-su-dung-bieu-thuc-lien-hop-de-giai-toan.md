---
layout: thtt_article
title: "Sử dụng biểu thức liên hợp để giải toán"
slug: 02-su-dung-bieu-thuc-lien-hop-de-giai-toan
section: "Dành cho Trung học cơ sở"
author: "Phạm Trung Kiên (GV THCS Hồ Tùng Mậu, Ân Thi, Hưng Yên)"
issue: 483
month: "09"
year: 2017
magazine_pages: "1–6"
pages: [3, 5, 6, 7, 8]
lang: vi
permalink: /thtt/483/02-su-dung-bieu-thuc-lien-hop-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong khi giải các bài toán có chứa dấu căn nếu ta biết khéo léo phân tích bài toán để sử dụng nhân với biểu thức liên hợp một cách hợp lí, sáng tạo thì ta sẽ tìm được lời giải bài toán rất ngắn gọn, độc đáo và thú vị. Bài viết này xin trình bày một số thí dụ về sử dụng biểu thức liên hợp trong giải toán.

## I. Sử dụng biểu thức liên hợp để tính giá trị của biểu thức

### Thí dụ 1
Tính giá trị của biểu thức:
$$S = \frac{1}{\sqrt{1}+\sqrt{2}} + \frac{1}{\sqrt{2}+\sqrt{3}} + \frac{1}{\sqrt{3}+\sqrt{4}} + \dots + \frac{1}{\sqrt{2017}+\sqrt{2018}}.$$

**Lời giải.** Ta có
$$\begin{aligned}
S &= \frac{1}{\sqrt{1}+\sqrt{2}} + \frac{1}{\sqrt{2}+\sqrt{3}} + \frac{1}{\sqrt{3}+\sqrt{4}} + \dots + \frac{1}{\sqrt{2017}+\sqrt{2018}} \\
  &= \frac{\sqrt{2}-\sqrt{1}}{1} + \frac{\sqrt{3}-\sqrt{2}}{1} + \frac{\sqrt{4}-\sqrt{3}}{1} + \dots + \frac{\sqrt{2018}-\sqrt{2017}}{1} \\
  &= \sqrt{2018} - 1.
\end{aligned}$$

### Thí dụ 2
Tính giá trị của biểu thức:
$$P = \frac{1}{2\sqrt{1}+1\sqrt{2}} + \frac{1}{3\sqrt{2}+2\sqrt{3}} + \frac{1}{4\sqrt{3}+3\sqrt{4}} + \dots + \frac{1}{2025\sqrt{2024}+2024\sqrt{2025}}.$$

**Lời giải.** Ta có:
$$\frac{1}{(k+1)\sqrt{k}+k\sqrt{k+1}} = \frac{1}{\sqrt{k}} - \frac{1}{\sqrt{k+1}} \qquad (*)$$

Thật vậy, với mỗi $k$ nguyên dương, ta có:
$$\frac{1}{(k+1)\sqrt{k}+k\sqrt{k+1}} = \frac{(k+1)\sqrt{k}-k\sqrt{k+1}}{\left[(k+1)\sqrt{k}\right]^2 - \left[k\sqrt{k+1}\right]^2} = \frac{(k+1)\sqrt{k}-k\sqrt{k+1}}{k(k+1)} = \frac{1}{\sqrt{k}} - \frac{1}{\sqrt{k+1}}.$$

Áp dụng đẳng thức $(*)$ lần lượt với $k$ bằng $1, 2, 3, 4, \dots, 2024$ ta được:
$$P = \frac{1}{\sqrt{1}} - \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} - \frac{1}{\sqrt{3}} + \dots + \frac{1}{\sqrt{2024}} - \frac{1}{\sqrt{2025}} = 1 - \frac{1}{\sqrt{2025}} = 1 - \frac{1}{45} = \frac{44}{45}.$$

### Thí dụ 3
Cho các số thực $x, y$ thỏa mãn
$$\left(x+\sqrt{2018+x^2}\right)\left(y+\sqrt{2018+y^2}\right) = 2018.$$
Tính giá trị của biểu thức $Q = x^{2017} + y^{2017} + 2018(x+y) + 1$.

**Lời giải.** Vì $\left(x+\sqrt{2018+x^2}\right)\left(y+\sqrt{2018+y^2}\right) = 2018$ suy ra
$$\left(\sqrt{2018+x^2}-x\right)\left(x+\sqrt{2018+x^2}\right)\left(y+\sqrt{2018+y^2}\right) = 2018\left(\sqrt{2018+x^2}-x\right)$$
$$\Rightarrow y + \sqrt{2018+y^2} = \sqrt{2018+x^2} - x \qquad (1)$$
Tương tự, ta có:
$$x + \sqrt{2018+x^2} = \sqrt{2018+y^2} - y \qquad (2)$$
Cộng theo vế của $(1)$ và $(2)$, ta được: $x + y = 0 \Rightarrow x = -y \Rightarrow x^{2017} = -y^{2017} \Rightarrow x^{2017} + y^{2017} = 0$.
Vậy $Q = 1$.

## II. Sử dụng biểu thức liên hợp để giải phương trình

### Thí dụ 4
Giải phương trình:
$$\sqrt{2018x-1} + \sqrt{4x-3} = \sqrt{3x+2} + \sqrt{2017x+4} \qquad (1)$$

**Lời giải.** ĐK: $x \ge \dfrac{3}{4}$. Khi đó
$$\begin{aligned}
(1) &\Leftrightarrow \sqrt{2018x-1} - \sqrt{2017x+4} + \sqrt{4x-3} - \sqrt{3x+2} = 0 \\
&\Leftrightarrow \frac{x-5}{\sqrt{2018x-1}+\sqrt{2017x+4}} + \frac{x-5}{\sqrt{4x-3}+\sqrt{3x+2}} = 0 \\
&\Leftrightarrow (x-5)\underbrace{\left(\frac{1}{\sqrt{2018x-1}+\sqrt{2017x+4}} + \frac{1}{\sqrt{4x-3}+\sqrt{3x+2}}\right)}_{A} = 0 \\
&\Leftrightarrow x - 5 = 0 \quad \left(\text{do } A > 0 \text{ với mọi } x \ge \frac{3}{4}\right) \\
&\Leftrightarrow x = 5 \text{ (thoả mãn ĐK).}
\end{aligned}$$
Vậy PT $(1)$ có nghiệm duy nhất $x = 5$.

### Thí dụ 5
Giải phương trình:
$$\sqrt{3x^2-7x+5} - \sqrt{x^2+2} = \sqrt{3x^2-5x+1} - \sqrt{x^2-x+4} \qquad (1)$$

*(Lưu ý: Bản scan gốc của THTT số 483 bị thiếu trang 2 — chứa lời giải Thí dụ 5 cùng các Thí dụ 6–10 — do trùng lặp trang 47. Phần tiếp theo dưới đây tiếp nối từ đầu trang 3.)*

Ta có:
$$\begin{aligned}
(2) &\Leftrightarrow 4\left(\frac{1}{\sqrt{x+2}+1}-\frac{1}{3}\right) - 3\left(\frac{1}{\sqrt{22-3x}+5}-\frac{1}{9}\right) - (x-2) = 0 \\
&\Leftrightarrow \frac{4(2-\sqrt{x+2})}{3(\sqrt{x+2}+1)} - \frac{4-\sqrt{22-3x}}{3(\sqrt{22-3x}+5)} - (x-2) = 0 \\
&\Leftrightarrow \frac{-4(x-2)}{3(\sqrt{x+2}+1)(\sqrt{x+2}+2)} - \frac{x-2}{(\sqrt{22-3x}+5)(\sqrt{22-3x}+4)} - (x-2) = 0 \\
&\Leftrightarrow (x-2)\left[\frac{-4}{3(\sqrt{x+2}+1)(\sqrt{x+2}+2)} - \frac{1}{(\sqrt{22-3x}+5)(\sqrt{22-3x}+4)} - 1\right] = 0 \\
&\Leftrightarrow x - 2 = 0 \quad \left(\text{do } \frac{-4}{3(\sqrt{x+2}+1)(\sqrt{x+2}+2)} - \frac{1}{(\sqrt{22-3x}+5)(\sqrt{22-3x}+4)} - 1 < 0\right) \\
&\Leftrightarrow x = 2 \text{ (thoả mãn ĐK).}
\end{aligned}$$
Vậy PT $(1)$ có tập nghiệm là $S = \{-1; 2\}$.

### Thí dụ 11
Giải phương trình:
$$\sqrt{\frac{1-x}{x}} = \frac{2x+x^2}{1+x^2} \qquad (1)$$

**Lời giải.** ĐK: $0 < x \le 1$. Khi đó
$$\begin{aligned}
(1) &\Leftrightarrow (1+x^2)\sqrt{1-x} = (2x+x^2)\sqrt{x} \\
&\Leftrightarrow x^2\left(\sqrt{1-x}-\sqrt{x}\right) + \left(\sqrt{1-x}-2x\sqrt{x}\right) = 0 \\
&\Leftrightarrow \frac{x^2(1-2x)}{\sqrt{1-x}+\sqrt{x}} + \frac{1-x-4x^3}{\sqrt{1-x}+2x\sqrt{x}} = 0 \\
&\Leftrightarrow \frac{x^2(1-2x)}{\sqrt{1-x}+\sqrt{x}} + \frac{(1-2x)(2x^2+x+1)}{\sqrt{1-x}+2x\sqrt{x}} = 0 \\
&\Leftrightarrow (1-2x)\underbrace{\left(\frac{x^2}{\sqrt{1-x}+\sqrt{x}} + \frac{2x^2+x+1}{\sqrt{1-x}+2x\sqrt{x}}\right)}_{A} = 0 \\
&\Leftrightarrow 1 - 2x = 0 \quad (\text{do } A > 0, \text{ với mọi } 0 < x \le 1) \\
&\Leftrightarrow x = \frac{1}{2} \text{ (thoả mãn ĐK).}
\end{aligned}$$
Vậy phương trình $(1)$ có nghiệm duy nhất $x = \dfrac{1}{2}$.

## III. Sử dụng biểu thức liên hợp để giải hệ phương trình

### Thí dụ 12
Giải hệ phương trình:
$$\begin{cases} \sqrt{x-2} - y\sqrt{y} = \sqrt{y-2} - x\sqrt{x} & (1) \\ 3x^2 - xy - 7x + y^2 + y - 9 = 0 & (2) \end{cases} \qquad \text{(I)}$$

**Lời giải.** ĐK: $x \ge 2;\ y \ge 2$.

Ta có:
$$\begin{aligned}
(1) &\Leftrightarrow \left(\sqrt{x-2}-\sqrt{y-2}\right) + \left(x\sqrt{x}-y\sqrt{y}\right) = 0 \\
&\Leftrightarrow \frac{x-y}{\sqrt{x-2}+\sqrt{y-2}} + \left(\sqrt{x}-\sqrt{y}\right)\left(x+\sqrt{xy}+y\right) = 0 \\
&\Leftrightarrow \left(\sqrt{x}-\sqrt{y}\right)\underbrace{\left(\frac{\sqrt{x}+\sqrt{y}}{\sqrt{x-2}+\sqrt{y-2}} + x + \sqrt{xy} + y\right)}_{A} = 0 \\
&\Leftrightarrow \sqrt{x} - \sqrt{y} = 0 \quad (\text{do } A > 0, \text{ với mọi } x \ge 2;\ y \ge 2) \\
&\Leftrightarrow x = y.
\end{aligned}$$
Thay $x = y$ vào PT $(2)$ ta được: $3x^2 - 6x - 9 = 0 \Leftrightarrow 3(x+1)(x-3) = 0 \Leftrightarrow \left[\begin{aligned} x &= -1 \text{ (loại)} \\ x &= 3 \text{ (thoả mãn } x \ge 2\text{)} \end{aligned}\right.$

Vậy hệ (I) có nghiệm duy nhất $(x; y) = (3; 3)$.

### Thí dụ 13
Giải hệ phương trình:
$$\begin{cases} \sqrt{2x+3} + \sqrt{4-y} = 4 & (1) \\ \sqrt{2y+3} + \sqrt{4-x} = 4 & (2) \end{cases} \qquad \text{(I)}$$

**Lời giải.** ĐK: $-\dfrac{3}{2} \le x; y \le 4$.

Trừ theo vế PT $(1)$ cho PT $(2)$, ta được:
$$\begin{aligned}
&\left(\sqrt{2x+3}-\sqrt{2y+3}\right) + \left(\sqrt{4-y}-\sqrt{4-x}\right) = 0 \\
&\Leftrightarrow \frac{2(x-y)}{\sqrt{2x+3}+\sqrt{2y+3}} + \frac{x-y}{\sqrt{4-x}+\sqrt{4-y}} = 0 \\
&\Leftrightarrow (x-y)\underbrace{\left(\frac{2}{\sqrt{2x+3}+\sqrt{2y+3}} + \frac{1}{\sqrt{4-x}+\sqrt{4-y}}\right)}_{A} = 0 \\
&\Leftrightarrow x - y = 0 \quad (\text{do } A > 0, \text{ với mọi } x, y \text{ thoả mãn ĐK}) \\
&\Leftrightarrow x = y.
\end{aligned}$$
Thay $x = y$ vào PT $(1)$, ta được:
$$\begin{aligned}
&\sqrt{2x+3} + \sqrt{4-x} = 4 \Leftrightarrow 2\sqrt{12+5x-2x^2} = 9-x \\
&\Leftrightarrow \begin{cases} x \le 9 \\ 4(12+5x-2x^2) = 81 - 18x + x^2 \end{cases} \Leftrightarrow \begin{cases} x \le 9 \\ 9x^2 - 38x + 33 = 0 \end{cases} \\
&\Leftrightarrow \begin{cases} x \le 9 \\ (x-3)(9x-11) = 0 \end{cases} \Leftrightarrow \left[\begin{aligned} x &= 3 \\ x &= \frac{11}{9} \end{aligned}\right. \text{ (thoả mãn ĐK).}
\end{aligned}$$
Vậy hệ PT (I) có hai nghiệm $(x; y)$ là: $(3; 3)$ và $\left(\dfrac{11}{9}; \dfrac{11}{9}\right)$.

### Thí dụ 14
Giải hệ phương trình:
$$\begin{cases} \sqrt{x+3} + \sqrt{y-2} = 5 & (1) \\ \sqrt{y+3} + \sqrt{x-2} = 5 & (2) \end{cases} \qquad \text{(I)}$$

**Lời giải.** ĐK: $x \ge 2;\ y \ge 2$.

Trừ theo vế các PT $(1)$ và $(2)$ ta được:
$$\sqrt{x+3} - \sqrt{x-2} = \sqrt{y+3} - \sqrt{y-2} \Leftrightarrow \frac{5}{\sqrt{x+3}+\sqrt{x-2}} = \frac{5}{\sqrt{y+3}+\sqrt{y-2}} \Leftrightarrow \sqrt{x+3}+\sqrt{x-2} = \sqrt{y+3}+\sqrt{y-2}.$$
- Nếu $x > y \ge 2 \Rightarrow \sqrt{x+3}+\sqrt{x-2} > \sqrt{y+3}+\sqrt{y-2}$.
- Nếu $y > x \ge 2 \Rightarrow \sqrt{x+3}+\sqrt{x-2} < \sqrt{y+3}+\sqrt{y-2}$.

Do đó $x = y$. Thay vào $(1)$ ta được:
$$\sqrt{x+3}+\sqrt{x-2} = 5 \Leftrightarrow \sqrt{x+3} = 5 - \sqrt{x-2} \Rightarrow \sqrt{x-2} = 2 \Leftrightarrow x = 6 \text{ (thoả mãn ĐK).}$$
Vậy hệ phương trình (I) có nghiệm duy nhất $(x; y) = (6; 6)$.

### Thí dụ 15
Giải hệ phương trình:
$$\begin{cases} \sqrt{x^2+91} = \sqrt{y-2} + y^2 & (1) \\ \sqrt{y^2+91} = \sqrt{x-2} + x^2 & (2) \end{cases} \qquad \text{(I)}$$

**Lời giải.** ĐK: $x \ge 2;\ y \ge 2$.

Trừ theo vế PT $(1)$ cho PT $(2)$ ta được:
$$\begin{aligned}
&\left(\sqrt{x^2+91}-\sqrt{y^2+91}\right) + \left(\sqrt{x-2}-\sqrt{y-2}\right) + (x^2-y^2) = 0 \\
&\Leftrightarrow \frac{x^2-y^2}{\sqrt{x^2+91}+\sqrt{y^2+91}} + \frac{x-y}{\sqrt{x-2}+\sqrt{y-2}} + (x-y)(x+y) = 0 \\
&\Leftrightarrow (x-y)\underbrace{\left(\frac{x+y}{\sqrt{x^2+91}+\sqrt{y^2+91}} + \frac{1}{\sqrt{x-2}+\sqrt{y-2}} + x+y\right)}_{A} = 0 \\
&\Leftrightarrow x - y = 0 \quad (\text{do } A > 0,\ \forall x, y \ge 2) \Leftrightarrow x = y.
\end{aligned}$$
Thay $x = y$ vào PT $(1)$ ta được: $\sqrt{x^2+91} = \sqrt{x-2} + x^2$
$$\begin{aligned}
&\Leftrightarrow \left(\sqrt{x^2+91}-10\right) - \left(\sqrt{x-2}-1\right) - (x^2-9) = 0 \\
&\Leftrightarrow \frac{x^2-9}{\sqrt{x^2+91}+10} - \frac{x-3}{\sqrt{x-2}+1} - (x-3)(x+3) = 0 \\
&\Leftrightarrow (x-3)\left[\frac{x+3}{\sqrt{x^2+91}+10} - \frac{1}{\sqrt{x-2}+1} - (x+3)\right] = 0 \\
&\Leftrightarrow (x-3)\underbrace{\left[(x+3)\left(\frac{1}{\sqrt{x^2+91}+10}-1\right) - \frac{1}{\sqrt{x-2}+1}\right]}_{A} = 0 \\
&\Leftrightarrow x - 3 = 0 \quad (\text{do } A < 0,\ \forall x \ge 2) \Leftrightarrow x = 3 \text{ (thoả mãn ĐK).}
\end{aligned}$$
Vậy HPT (I) có nghiệm duy nhất $(x; y) = (3; 3)$.

### Thí dụ 16
Giải hệ phương trình sau:
$$\begin{cases} x^2 + 4y^2 + \dfrac{16xy}{x+2y} = 16 & (1) \\ \sqrt{x^2+16} + \dfrac{5}{2}\sqrt{x+2y} = 2x + \sqrt{x^2+7} & (2) \end{cases} \qquad \text{(I)}$$

**Lời giải.** ĐK: $x + 2y > 0$. Ta có:
$$\begin{aligned}
(1) &\Leftrightarrow (x+2y)\left[(x+2y)^2 - 4xy\right] + 16xy = 16(x+2y) \\
&\Leftrightarrow (x+2y)\left[(x+2y)^2 - 16\right] - 4xy(x+2y-4) = 0 \\
&\Leftrightarrow (x+2y-4)\left[x^2 + 4y^2 + 4(x+2y)\right] = 0 \\
&\Leftrightarrow x + 2y - 4 = 0 \quad \left(\text{vì } x+2y>0 \text{ nên } x^2+4y^2+4(x+2y)>0\right).
\end{aligned}$$
Thay $x + 2y = 4$ vào PT $(2)$ ta được:
$$\sqrt{x^2+16} + 5 = 2x + \sqrt{x^2+7} \Leftrightarrow \sqrt{x^2+16} - \sqrt{x^2+7} = 2x - 5 \qquad (3)$$
Ta có, với mọi $x$ thì $\sqrt{x^2+16} > \sqrt{x^2+7} \Rightarrow \sqrt{x^2+16} - \sqrt{x^2+7} > 0 \Rightarrow 2x - 5 > 0 \Rightarrow x > \dfrac{5}{2}$.

Khi đó:
$$\begin{aligned}
(3) &\Leftrightarrow \sqrt{x^2+16} - 5 = 2x - 6 + \sqrt{x^2+7} - 4 \\
&\Leftrightarrow \frac{x^2-9}{\sqrt{x^2+16}+5} = 2(x-3) + \frac{x^2-9}{\sqrt{x^2+7}+4} \\
&\Leftrightarrow (x-3)\left(\frac{x+3}{\sqrt{x^2+16}+5} - \frac{x+3}{\sqrt{x^2+7}+4} - 2\right) = 0 \\
&\Leftrightarrow \left[\begin{aligned} &x - 3 = 0 \\ &\frac{x+3}{\sqrt{x^2+16}+5} - \frac{x+3}{\sqrt{x^2+7}+4} - 2 = 0 \qquad (4) \end{aligned}\right.
\end{aligned}$$
- Với $x = 3$ thay vào $x + 2y = 4$ ta có $y = \dfrac{1}{2}$ *(bản in gốc ghi nhầm $2x+3y=4 \Rightarrow y=-\frac{2}{3}$)*.
- Giải PT $(4)$: Vì $x > \dfrac{5}{2} \Rightarrow x + 3 > 0$; với mọi $x$ ta có $\sqrt{x^2+16} + 5 > \sqrt{x^2+7} + 4 > 0 \Rightarrow \dfrac{x+3}{\sqrt{x^2+16}+5} < \dfrac{x+3}{\sqrt{x^2+7}+4} \Rightarrow \dfrac{x+3}{\sqrt{x^2+16}+5} - \dfrac{x+3}{\sqrt{x^2+7}+4} - 2 < 0$.

Suy ra PT $(4)$ vô nghiệm. Vậy hệ PT (I) có nghiệm duy nhất $(x; y) = \left(3; \dfrac{1}{2}\right)$ *(bản in gốc ghi $\left(3; -\frac{2}{3}\right)$)*.

## IV. Sử dụng biểu thức liên hợp để giải bất phương trình

### Thí dụ 17
Giải bất phương trình:
$$\sqrt{2017x-2} - \sqrt{2018x-5} \le x - 3 \qquad (1)$$

**Lời giải.** ĐK: $x \ge \dfrac{5}{2018}$. Khi đó:
$$(1) \Leftrightarrow \frac{3-x}{\sqrt{2017x-2}+\sqrt{2018x-5}} \le x - 3 \Leftrightarrow (x-3)\left(1 + \frac{1}{\sqrt{2017x-2}+\sqrt{2018x-5}}\right) \ge 0 \Leftrightarrow x - 3 \ge 0 \Leftrightarrow x \ge 3.$$
Vậy nghiệm của BPT $(1)$ là $x \ge 3$.

### Thí dụ 18
Giải bất phương trình:
$$\frac{2x^2}{\left(3-\sqrt{9+2x}\right)^2} < x + 21 \qquad (1)$$

**Lời giải.** ĐK: $\begin{cases} 9 + 2x \ge 0 \\ 3 - \sqrt{9+2x} \neq 0 \end{cases} \Leftrightarrow \begin{cases} x \ge -\dfrac{9}{2} \\ x \neq 0 \end{cases}$.

Khi đó:
$$(1) \Leftrightarrow \frac{\left(3+\sqrt{9+2x}\right)^2}{2} < x + 21 \Leftrightarrow \sqrt{9+2x} < 4 \Leftrightarrow 0 \le 9+2x < 16 \Leftrightarrow -\frac{9}{2} \le x < \frac{7}{2}.$$
Kết hợp với ĐK ta có BPT $(1)$ có tập nghiệm là $S = \left\{x \in \mathbb{R} \;\middle|\; -\dfrac{9}{2} \le x < \dfrac{7}{2};\ x \neq 0\right\}$.

### Thí dụ 19
Giải bất phương trình:
$$2\sqrt{\frac{x^2+x+1}{x+4}} + x^2 - 4 \le \frac{2}{\sqrt{x^2+1}} \qquad (1)$$

**Lời giải.** ĐK: $x > -4$. Khi đó
$$\begin{aligned}
(1) &\Leftrightarrow 2\left(\sqrt{\frac{x^2+x+1}{x+4}} - 1\right) + x^2 - 3 \le \frac{2}{\sqrt{x^2+1}} - 1 \\
&\Leftrightarrow 2\left(\sqrt{\frac{x^2+x+1}{x+4}} - 1\right) + x^2 - 3 \le \frac{2-\sqrt{x^2+1}}{\sqrt{x^2+1}} \\
&\Leftrightarrow 2 \cdot \frac{\dfrac{x^2+x+1}{x+4}-1}{\sqrt{\dfrac{x^2+x+1}{x+4}}+1} + x^2 - 3 \le \frac{4-(x^2+1)}{\left(\sqrt{x^2+1}+2\right)\sqrt{x^2+1}} \\
&\Leftrightarrow \frac{2(x^2-3)}{\sqrt{(x+4)(x^2+x+1)}+x+4} + x^2 - 3 + \frac{x^2-3}{\sqrt{x^2+1}\left(\sqrt{x^2+1}+2\right)} \le 0 \\
&\Leftrightarrow (x^2-3)\underbrace{\left[\frac{2}{\sqrt{(x+4)(x^2+x+1)}+x+4} + \frac{1}{\sqrt{x^2+1}\left(\sqrt{x^2+1}+2\right)} + 1\right]}_{A} \le 0 \\
&\Leftrightarrow x^2 - 3 \le 0 \quad (\text{do } A > 0,\ \forall x > -4) \\
&\Leftrightarrow -\sqrt{3} \le x \le \sqrt{3} \text{ (thoả mãn ĐK).}
\end{aligned}$$
Vậy BPT $(1)$ có nghiệm là $-\sqrt{3} \le x \le \sqrt{3}$.

## V. Sử dụng biểu thức liên hợp để tìm giá trị lớn nhất, giá trị nhỏ nhất của biểu thức

### Thí dụ 20
Cho các số thực $x, y$ thỏa mãn điều kiện $\sqrt{x-1} - y\sqrt{y} = \sqrt{y-1} - x\sqrt{x}$. Tìm giá trị nhỏ nhất của biểu thức $S = x^2 + 3xy - 2y^2 - 8y + 5$.

**Lời giải.** ĐK: $x \ge 1;\ y \ge 1$.
- Nếu $x = y = 1 \Rightarrow S = -1$.
- Xét $x \ge 1;\ y \ge 1$ và $x \neq 1$ hoặc $y \neq 1$. Ta có:
$$\begin{aligned}
&\sqrt{x-1} - y\sqrt{y} = \sqrt{y-1} - x\sqrt{x} \\
&\Leftrightarrow \left(\sqrt{x-1}-\sqrt{y-1}\right) + \left(x\sqrt{x}-y\sqrt{y}\right) = 0 \\
&\Leftrightarrow \frac{x-y}{\sqrt{x-1}+\sqrt{y-1}} + \left(\sqrt{x}-\sqrt{y}\right)\left(x+\sqrt{xy}+y\right) = 0 \\
&\Leftrightarrow \frac{\left(\sqrt{x}-\sqrt{y}\right)\left(\sqrt{x}+\sqrt{y}\right)}{\sqrt{x-1}+\sqrt{y-1}} + \left(\sqrt{x}-\sqrt{y}\right)\left(x+\sqrt{xy}+y\right) = 0 \\
&\Leftrightarrow \left(\sqrt{x}-\sqrt{y}\right)\underbrace{\left(\frac{\sqrt{x}+\sqrt{y}}{\sqrt{x-1}+\sqrt{y-1}} + x + \sqrt{xy} + y\right)}_{A} = 0 \\
&\Leftrightarrow \sqrt{x} - \sqrt{y} = 0 \quad (\text{do } A > 0,\ \forall x, y \ge 1 \text{ và } x \neq 1 \text{ hoặc } y \neq 1) \\
&\Leftrightarrow x = y.
\end{aligned}$$
Khi đó, ta có $S = 2x^2 - 8x + 5 = 2(x-2)^2 - 3 \ge -3$.
$S = -3$ khi $x = y = 2$. Vậy $\min S = -3$ khi $x = y = 2$.

### Thí dụ 21
Cho các số thực $x, y$ thỏa mãn điều kiện $\sqrt{x+2} - y^3 = \sqrt{y+2} - x^3$. Tìm giá trị lớn nhất của biểu thức: $P = x^2 - 2xy + 4x - y^2 + 2017$.

**Lời giải.** ĐK: $x \ge -2;\ y \ge -2$.
- Nếu $x = y = -2 \Rightarrow P = 2001$.
- Xét $x \ge -2;\ y \ge -2$ và $x \neq -2$ hoặc $y \neq -2$. Ta có:
$$\begin{aligned}
\sqrt{x+2} - y^3 = \sqrt{y+2} - x^3 &\Leftrightarrow \left(\sqrt{x+2}-\sqrt{y+2}\right) + (x^3-y^3) = 0 \\
&\Leftrightarrow \frac{x-y}{\sqrt{x+2}+\sqrt{y+2}} + (x-y)(x^2+xy+y^2) = 0 \\
&\Leftrightarrow (x-y)\underbrace{\left(\frac{1}{\sqrt{x+2}+\sqrt{y+2}} + x^2+xy+y^2\right)}_{A} = 0 \\
&\Leftrightarrow x - y = 0 \quad (\text{do } A > 0,\ \forall x \ge -2;\ y \ge -2 \text{ và } x \neq -2 \text{ hoặc } y \neq -2) \\
&\Leftrightarrow x = y.
\end{aligned}$$
Khi đó, ta có $P = -2x^2 + 4x + 2017 = 2019 - 2(x-1)^2 \le 2019$.
$P = 2019$ khi $x = y = 1$. Vậy $\max P = 2019$ khi $x = y = 1$.

## Bài tập tự luyện

**Bài 1.** Tính giá trị của biểu thức sau:
$$P = \frac{1}{1+\sqrt{5}} + \frac{1}{\sqrt{5}+\sqrt{9}} + \frac{1}{\sqrt{9}+\sqrt{13}} + \frac{1}{\sqrt{13}+\sqrt{17}} + \dots + \frac{1}{\sqrt{2005}+\sqrt{2009}} + \frac{1}{\sqrt{2009}+\sqrt{2013}}.$$

**Bài 2.** Chứng minh rằng:
$$\frac{1}{\sqrt{1}+\sqrt{3}} + \frac{1}{\sqrt{5}+\sqrt{7}} + \frac{1}{\sqrt{9}+\sqrt{11}} + \dots + \frac{1}{\sqrt{97}+\sqrt{99}} > \frac{9}{4}.$$

*HD:* Đặt
$$P = \frac{1}{\sqrt{1}+\sqrt{3}} + \frac{1}{\sqrt{5}+\sqrt{7}} + \frac{1}{\sqrt{9}+\sqrt{11}} + \dots + \frac{1}{\sqrt{97}+\sqrt{99}},$$
$$P_1 = \frac{1}{\sqrt{3}+\sqrt{5}} + \frac{1}{\sqrt{7}+\sqrt{9}} + \frac{1}{\sqrt{11}+\sqrt{13}} + \dots + \frac{1}{\sqrt{99}+\sqrt{101}}.$$
Ta có $P > P_1$ suy ra $2P > P + P_1$. Lại có
$$P + P_1 = \frac{1}{\sqrt{1}+\sqrt{3}} + \frac{1}{\sqrt{3}+\sqrt{5}} + \frac{1}{\sqrt{5}+\sqrt{7}} + \dots + \frac{1}{\sqrt{97}+\sqrt{99}} + \frac{1}{\sqrt{99}+\sqrt{101}} = \frac{\sqrt{3}-\sqrt{1}}{2} + \frac{\sqrt{5}-\sqrt{3}}{2} + \dots + \frac{\sqrt{101}-\sqrt{99}}{2} = \frac{\sqrt{101}-\sqrt{1}}{2} > \frac{9}{2}.$$
Suy ra $P > \dfrac{9}{4}$. Vậy $\dfrac{1}{\sqrt{1}+\sqrt{3}} + \dfrac{1}{\sqrt{5}+\sqrt{7}} + \dfrac{1}{\sqrt{9}+\sqrt{11}} + \dots + \dfrac{1}{\sqrt{97}+\sqrt{99}} > \dfrac{9}{4}$.

**Bài 3.** Cho $\left(x+\sqrt{2011+x^2}\right)\left(y+\sqrt{2011+y^2}\right) = 2011$. Tính giá trị biểu thức $T = x^{2011} + y^{2011}$. *(Trích đề thi HSG Toán lớp 9 tỉnh Phú Thọ năm học 2010 – 2011)*

**Bài 4.** Giải các phương trình sau:
a) $\sqrt{4x-1} + \sqrt{34x-3} = \sqrt{33x+2} + \sqrt{3x+4}$
b) $\sqrt{3x^2-5x+1} - \sqrt{x^2-2} = \sqrt{3(x^2-x-1)} - \sqrt{x^2-3x+4}$
c) $\sqrt[3]{x-2} + \sqrt{x-1} = 5$
d) $\sqrt{3x+1} - \sqrt{6-x} + 3x^2 - 14x - 8 = 0$
e) $\left(\sqrt{3x+1}-\sqrt{x+2}\right)\left(\sqrt{3x^2+7x+2}+4\right) = 4x - 2$
f) $\sqrt{x+3} + \sqrt{x+8} + x^2 + 3x - 9 = 0$
g) $\sqrt[3]{2x+2} + \sqrt[3]{2x+1} = \sqrt[3]{2x^2} + \sqrt[3]{2x^2+1}$
h) $\sqrt{2x+4} - 2\sqrt{2-x} = \dfrac{6x-4}{\sqrt{x^2+4}}$

**Bài 5.** Giải các hệ phương trình sau:
a) $\begin{cases} \sqrt{x+3} + \sqrt{10-y} = 5 \\ \sqrt{y+3} + \sqrt{10-x} = 5 \end{cases}$
b) $\begin{cases} \sqrt{x+1} + \sqrt{y-2} = 3 \\ \sqrt{y+1} + \sqrt{x-2} = 3 \end{cases}$
c) $\begin{cases} 2\sqrt{x^2+5} = 2\sqrt{y-1} + y^2 \\ 2\sqrt{y^2+5} = 2\sqrt{x-1} + x^2 \end{cases}$
d) $\begin{cases} \sqrt{x} + \sqrt{3-y} = \sqrt{3} \\ \sqrt{y} + \sqrt{3-x} = \sqrt{3} \end{cases}$
e) $\begin{cases} x^2 + y^2 + \dfrac{8xy}{x+y} = 16 \\ \sqrt{x^2+12} + \dfrac{5}{2}\sqrt{x+y} = 3x + \sqrt{x^2+5} \end{cases}$

**Bài 6.** Giải các bất phương trình sau:
a) $\sqrt{x-2} - \sqrt{3x-5} \le 2x - 3$
b) $9(x+1)^2 \le (3x+7)\left(1-\sqrt{3x+4}\right)^2$
c) $\sqrt{x^2+2x+92} \ge x^2 + 2x + \sqrt{x-1} + 1$

**Bài 7.** Cho các số thực $x, y$ thỏa mãn $\sqrt{x+5} - y^3 = \sqrt{y+5} - x^3$. Tìm GTNN của biểu thức $P = 4x^2 - 3xy + y^2 + x + y + 1$.

**Bài 8.** Cho các số thực $x, y$ thỏa mãn $\sqrt{2013x+1} - (y+1)\sqrt{y+1} = \sqrt{2013y+1} - (x+1)\sqrt{x+1}$. Tìm GTLN của biểu thức $Q = x^2 - 3xy + y^2 - 3x + 7y + 10$.
