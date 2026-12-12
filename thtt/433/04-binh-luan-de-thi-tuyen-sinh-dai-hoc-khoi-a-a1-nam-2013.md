---
layout: thtt_article
title: "Bình luận về Đề thi tuyển sinh vào Đại học khối A – A₁ năm 2013"
slug: "04-binh-luan-de-thi-tuyen-sinh-dai-hoc-khoi-a-a1-nam-2013"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Thanh Loan (Hải Dương), Quang Phúc (Nghệ An)"
issue: 433
month: "7"
year: 2013
magazine_pages: "6–9"
pages: "6–9"
lang: vi
permalink: /thtt/433/04-binh-luan-de-thi-tuyen-sinh-dai-hoc-khoi-a-a1-nam-2013/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/photos/header-chuan-bi-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học — Bình luận về Đề thi tuyển sinh vào Đại học khối A – A1 năm 2013">
</figure>

> **LTS.** Đề thi tuyển sinh vào Đại học Khối A và Khối A₁ năm nay phù hợp với chương trình và cấu trúc đề thi tuyển sinh của Bộ Giáo dục và Đào tạo đã ban hành. Kiến thức được trải đều theo ba năm học ở bậc THPT. Có một số câu trong đề mang tính chất phân loại học sinh như **Câu 3, Câu 5, Câu 6, Câu 7b**.
> Dưới đây là phần hướng dẫn và nhận xét một số câu tương đối khó trong đề thi của các thầy cô giáo *Thanh Loan* (Hải Dương), *Quang Phúc* (Nghệ An).

---

### CÂU 1b.
*Cho hàm số $y = -x^3 + 3x^2 + 3mx - 1$ (1) với $m$ là tham số thực. Tìm $m$ để hàm số (1) nghịch biến trên khoảng $(0; +\infty)$.*

**Hướng dẫn.** Ta có $y' = -3x^2 + 6x + 3m$. Hàm số (1) nghịch biến trên khoảng $(0; +\infty)$ khi và chỉ khi $y' = -3x^2 + 6x + 3m \le 0, \forall x > 0$.

*Cách 1.* Xảy ra hai trường hợp:

1) $\Delta' \le 0$ (vì khi đó $y' \le 0, \forall x \in \mathbb{R}$, hàm số nghịch biến trên $\mathbb{R}$). Ta có $\Delta' \le 0 \Leftrightarrow 9 + 9m \le 0 \Leftrightarrow m \le -1$.
2) PT $y' = 0$ có hai nghiệm phân biệt thỏa mãn $x_1 < x_2 \le 0$. Khi đó $x_1 + x_2 < 0$, nhưng trường hợp này không thể vì $x_1 + x_2 = 2 > 0$. Vậy $m \le -1$.

*Cách 2.* $y' \le 0, \forall x > 0 \Leftrightarrow m \le x^2 - 2x, x > 0 \Leftrightarrow m \le \min_{x > 0}(x^2 - 2x)$.

Lập bảng biến thiên hàm số $f(x) = x^2 - 2x$ trên $(0; +\infty)$:

| $x$ | $0$ | | $1$ | | $+\infty$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $f(x)$ | $0$ | $\searrow$ | $-1$ | $\nearrow$ | $+\infty$ |

Từ bảng biến thiên ta nhận thấy $\min_{x > 0} f(x) = -1$. Vậy $m \le -1$. $\blacksquare$

**★ Bài luyện tập.** *Tìm $m$ để hàm số $y = \dfrac{1}{3}x^3 - (3m-1)x^2 + (m+3)x + 4m - 3$ đồng biến trong khoảng $(1; +\infty)$.*

### CÂU 3.
*Giải hệ phương trình*

$$\begin{cases} \sqrt{x+1} + \sqrt[4]{x-1} - \sqrt{y^4+2} = y \\ x^2 + 2x(y-1) + y^2 - 6y + 1 = 0 \end{cases} \quad (x, y \in \mathbb{R}).$$

**Hướng dẫn.** *Cách 1.* Điều kiện $x \ge 1$.

Biến đổi PT thứ hai thành $(x + y - 1)^2 = 4y$ (1), suy ra $y \ge 0$.

Từ PT thứ nhất ta có

$$\sqrt{x+1} + \sqrt[4]{x-1} = \sqrt{(y^4+1)+1} + \sqrt[4]{(y^4+1)-1}. \tag{2}$$

Xét hàm số $f(t) = \sqrt{t+1} + \sqrt[4]{t-1}$ trên $[1; +\infty)$, ta có

$$f'(t) = \frac{1}{2\sqrt{t+1}} + \frac{1}{4\sqrt[4]{(t-1)^3}} > 0, \quad \forall t \ge 1,$$

nên hàm số $f(t)$ đồng biến trên $[1; +\infty)$.

Từ PT (2) có $f(x) = f(y^4+1) \Leftrightarrow x = y^4 + 1$.

Thay vào PT (1) được

$$(y^4 + y)^2 = 4y \Leftrightarrow y(y^7 + 2y^4 + y - 4) = 0.$$

- Với $y = 0$, tìm được $x = 1$.
- Với $y^7 + 2y^4 + y - 4 = 0$ (3): xét hàm số $g(y) = y^7 + 2y^4 + y - 4$ có $g'(y) = 7y^6 + 8y^3 + 1 > 0$ với $\forall y \ge 0$, nên hàm số $g(y)$ đồng biến trên $(0; +\infty)$ và $g(1) = 0$. Suy ra $y = 1$ là nghiệm duy nhất của PT (3). Từ đó $x = 2$.

Hệ PT có hai nghiệm $(x; y)$ là $(1; 0)$ và $(2; 1)$.

*Cách 2.* Ta coi $x^2 + 2(y-1)x + y^2 - 6y + 1 = 0$ là PT bậc hai ẩn $x$ có biệt thức $\Delta' = (y-1)^2 - (y^2 - 6y + 1) = 4y \Rightarrow y \ge 0$ và do đó $x = -y + 1 + 2\sqrt{y}$ (vì $x \ge 1$). Tương tự cách 1 dựa vào tính chất hàm số suy ra $x = y^4 + 1$. Dẫn đến $y^4 + 1 = -y + 1 + 2\sqrt{y} \Leftrightarrow y^4 + y = 2\sqrt{y} \Leftrightarrow y(y^7 + 2y^4 + y - 4) = 0$. Rồi làm phần tiếp theo như cách 1. $\blacksquare$

**➤ Nhận xét.** Đây là bài tương đối khó, thí sinh phải biết dùng tính chất hàm số để tìm ra $x = y^4 + 1$. Ngoài ra phải biết dựa vào sự biến thiên hàm số để giải phương trình bậc 7.

**★ Bài luyện tập.** *Giải hệ phương trình*

$$\begin{cases} e^{y^2 - x^2} = \dfrac{x^2 + 1}{y^2 + 1} \\ x^2 - 2x(y-1) + y^2 - 6y + 4 = 0. \end{cases}$$

### CÂU 5.
*Cho hình chóp $S.ABC$ có đáy là tam giác vuông tại $A$, $\widehat{ABC} = 30^\circ$, $SBC$ là tam giác đều cạnh $a$ và mặt bên $SBC$ vuông góc với đáy. Tính theo $a$ thể tích của khối chóp $S.ABC$ và khoảng cách từ điểm $C$ đến mặt phẳng $(SAB)$.*

**Hướng dẫn.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/figures/fig-04-cau-5.svg' | relative_url }}" alt="Hình vẽ Câu 5 — Hình chóp S.ABC">
</figure>

- Gọi $H$ là trung điểm của $BC$ thì $SH \perp BC$. Theo giả thiết $\text{mp}(SBC) \perp \text{mp}(ABC)$, nên $SH \perp \text{mp}(ABC)$. Do $SBC$ là tam giác đều cạnh $a$ nên $SH = \dfrac{a\sqrt{3}}{2}$, suy ra

$$V_{S.ABC} = \frac{1}{3} SH \cdot S_{ABC} = \frac{1}{3} \cdot \frac{a\sqrt{3}}{2} \cdot \frac{1}{2} \cdot \frac{a}{2} \cdot \frac{a\sqrt{3}}{2} = \frac{a^3}{16} \text{ (đvtt)}.$$

- Gọi $K$ là trung điểm của $AB$ thì $HK \perp AB$. Theo định lí ba đường vuông góc ta thấy $SK \perp AB$.

*Cách 1.* Áp dụng Định lí Pythagore cho tam giác vuông $SHK$ ta có

$$SK^2 = SH^2 + KH^2 = \frac{3a^2}{4} + \frac{a^2}{16} = \frac{13a^2}{16} \Rightarrow SK = \frac{a\sqrt{13}}{4}.$$

Từ đó $S_{SAB} = \dfrac{1}{2} SK \cdot AB = \dfrac{1}{2} \cdot \dfrac{a\sqrt{13}}{4} \cdot \dfrac{a\sqrt{3}}{2} = \dfrac{a^2\sqrt{39}}{16}$.

Vậy $d(C, (SAB)) = \dfrac{3V_{S.ABC}}{S_{SAB}} = \dfrac{a\sqrt{39}}{13}$.

*Cách 2.* Trong mặt phẳng $(SHK)$ kẻ $HI \perp SK$, dễ chứng minh $HI \perp (SAB)$. Ta có

$$HI = \frac{SH \cdot KH}{\sqrt{SH^2 + KH^2}} = a\sqrt{\frac{3}{52}}.$$

Từ đó chú ý rằng $d(C, (SAB)) = 2HI$ ta được $d(C, (SAB)) = \dfrac{a\sqrt{39}}{13}$. $\blacksquare$

**➤ Nhận xét.** +) Ý thứ nhất của câu này khá cơ bản. Mấu chốt để tính được $V_{S.ABC}$ là việc xác định đường cao $SH$ của hình chóp $S.ABC$ thông qua sự kiện $(SBC) \perp (ABC)$.
+) Ở cách 1 ý thứ 2, ý tưởng tự nhiên là tính diện tích tam giác $ASB$ (bởi vì ta đã tính được $V_{S.ABC}$). Ở cách 2 cần có sự liên tưởng đến định lí Thales để nhận ra $d(C, (SAB)) = 2HI$ (trong đó $HI \perp SK$ và do đó $HI \perp (SAB)$).

**★ Bài luyện tập.** *Cho hình chóp $S.ABC$ có đáy là tam giác đều cạnh $a$. Tam giác $SAC$ cân tại $S$, $\widehat{SBC} = 60^\circ$. Mặt phẳng $(SAC)$ vuông góc với mặt phẳng $(ABC)$. Tính thể tích khối chóp $S.ABC$ và khoảng cách từ $C$ đến mặt phẳng $(SAB)$.*

### CÂU 6.
*Cho các số thực dương $a, b, c$ thỏa mãn điều kiện $(a+c)(b+c) = 4c^2$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{32a^3}{(b+3c)^3} + \frac{32b^3}{(a+3c)^3} - \frac{\sqrt{a^2+b^2}}{c}.$$

**Hướng dẫn.** Từ $(a+c)(b+c) = 4c^2$ suy ra $\left(\dfrac{a}{c}+1\right)\left(\dfrac{b}{c}+1\right) = 4$.

Đặt $x = \dfrac{a}{c}$, $y = \dfrac{b}{c}$ thì $(x+1)(y+1) = 4 \Leftrightarrow xy = 3 - (x+y)$; $x > 0, y > 0$.

Đặt $x+y = t$ ($t > 0$) thì $xy = 3 - t$; $x^2 + y^2 = t^2 + 2t - 6$.

Do $(x+y)^2 \ge 4xy$ nên $t^2 \ge 4(3-t) \Leftrightarrow t^2 + 4t - 12 \ge 0$ nên $t \ge 2$ (do $t \ge 0$). Ta có

$$P = 32\left(\frac{x}{y+3}\right)^3 + 32\left(\frac{y}{x+3}\right)^3 - \sqrt{x^2+y^2}.$$

Áp dụng BĐT $4(m^3+n^3) \ge (m+n)^3$ với $m \ge 0, n \ge 0$. Ta có

$$\begin{aligned}
P &\ge 8\left(\frac{x}{y+3} + \frac{y}{x+3}\right)^3 - \sqrt{x^2+y^2} \\
  &= 8\left(\frac{x^2+y^2+3(x+y)}{xy+3(x+y)+9}\right)^3 - \sqrt{x^2+y^2} \\
  &= 8\left(\frac{t^2+5t-6}{2t+12}\right)^3 - \sqrt{t^2+2t-6} = (t-1)^3 - \sqrt{t^2+2t-6}.
\end{aligned}$$

Xét hàm số $f(t) = (t-1)^3 - \sqrt{t^2+2t-6}$ trên $[2; +\infty)$. Ta có

$$f'(t) = 3(t-1)^2 - \frac{t+1}{\sqrt{t^2+2t-6}} \ge 3(t-1)^2 - \frac{t+1}{2} = g(t) \quad (\text{do } \sqrt{t^2+2t-6} \ge 2 \text{ khi } t \ge 2).$$

Vì $g'(t) = 6(t-1) - \dfrac{1}{2} > 0$ khi $t \ge 2$ nên $g(t)$ là hàm số đồng biến trên $[2; +\infty)$, suy ra $g(t) \ge g(2) = 3 - \dfrac{3}{2} > 0$.

Do đó $f'(t) > 0$ khi $t \ge 2$, hàm số $f(t)$ đồng biến trên $[2; +\infty)$ nên $P \ge f(t) \ge f(2) = 1 - \sqrt{2}$.

Khi $a = b = c$ thì $P = 1 - \sqrt{2}$. Do đó giá trị nhỏ nhất của $P$ là $1 - \sqrt{2}$. $\blacksquare$

**➤ Nhận xét.** Đây là câu phân loại khó nhất của đề thi, đòi hỏi thí sinh phải biết khéo léo đánh giá đưa việc tìm cực trị của biểu thức nhiều biến về tìm cực trị của biểu thức một biến. Đồng thời phải biết khai thác tính đơn điệu của hàm số để chứng minh BĐT.

**★ Bài luyện tập.** *Cho các số thực dương $a, b, c$ thỏa mãn điều kiện $(a+2c)(b+2c) = 16c^2$. Tìm giá trị nhỏ nhất của biểu thức*

$$Q = \frac{128a^4}{(b+6c)^4} + \frac{128b^4}{(a+6c)^4} + \frac{\sqrt{a^2+b^2}}{c}.$$

### CÂU 7b.
*Trong mặt phẳng với hệ tọa độ $Oxy$ cho đường thẳng $\Delta: x - y = 0$. Đường tròn $(C)$ có bán kính $R = \sqrt{10}$ cắt $\Delta$ tại hai điểm $A$ và $B$ sao cho $AB = 4\sqrt{2}$. Tiếp tuyến của $(C)$ tại $A$ và $B$ cắt nhau tại một điểm thuộc tia $Oy$. Viết phương trình đường tròn $(C)$.*

**Hướng dẫn.** Gọi $I$ là tâm đường tròn $(C)$. Giả sử hai tiếp tuyến của đường tròn $(C)$ cắt nhau tại điểm $P \in Oy$, $H$ là giao điểm của $PI$ và $AB$ (hình vẽ). Áp dụng Định lí Pythagore cho tam giác vuông $AHI$ có $IH^2 = IA^2 - AH^2 = 2$, suy ra $IH = \sqrt{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/figures/fig-04-cau-7b.svg' | relative_url }}" alt="Hình vẽ Câu 7b — Đường tròn (C) và đường thẳng Delta">
</figure>

Lại có $IA^2 = IH \cdot IP$, nên $IP = 5\sqrt{2} \Rightarrow PH = 4\sqrt{2}$.

Do $PI \perp \Delta$ nên PT của $PI$ có dạng $x + y + k = 0$ và $P(0; -k)$ (trong đó $k \le 0$, vì $P$ thuộc tia $Oy$).

Ta có $PH = d(P; \Delta) = \dfrac{|k|}{\sqrt{2}} = 4\sqrt{2} \Rightarrow k = -8$ (vì $k \le 0$). Với $k = -8$, giả sử $I(a; -a+8)$. Từ điều kiện $d(I; \Delta) = IH = \sqrt{2}$, ta tìm được $a = 5$ hoặc $a = 3$.

Dễ kiểm tra với $a = 3$ thì $P$ và $I$ nằm cùng phía đối với đường thẳng $AB$ (hay $\Delta$) (vô lí). Do đó phương trình đường tròn cần tìm là $(x-5)^2 + (y-3)^2 = 10$. $\blacksquare$

**➤ Nhận xét.** Để lập được phương trình đường tròn $(C)$ chúng ta phải xác định tọa độ tâm $I$ của nó. Muốn vậy ta khai thác triệt để hai kết quả $d(P; \Delta) = PH = 4\sqrt{2}$ và $d(I; \Delta) = IH = \sqrt{2}$ (trong đó $H = PI \cap AB$). Lưu ý rằng, nếu không để ý đến giả thiết $P$ thuộc tia $Oy$ và không xét vị trí tương đối giữa $P$ và $I$ đối với đường thẳng $\Delta$ thì rất có thể sẽ đưa ra những đáp án thiếu chính xác.

### CÂU 9a.
*Gọi $S$ là tập hợp tất cả các số tự nhiên gồm ba chữ số phân biệt được chọn từ các chữ số $1; 2; 3; 4; 5; 6; 7$. Xác định số phần tử của $S$. Chọn ngẫu nhiên một số từ $S$, tính xác suất để số được chọn là số chẵn.*

**Hướng dẫn.**
- Mỗi cách chọn số gồm ba chữ số phân biệt từ các chữ số $1, 2, 3, 4, 5, 6, 7$ là một chỉnh hợp chập $3$ của $7$. Vì vậy số phần tử của $S$ là $A_7^3 = 210$.
- Gọi số cần lập là $x = \overline{abc}$. Vì $x$ là số chẵn nên $c \in \{2; 4; 6\}$, do đó có $3$ cách chọn $c$. Ứng với mỗi cách chọn $c$ có $A_6^2$ cách chọn $\overline{ab}$. Do đó có tất cả $3 \cdot A_6^2 = 90$ số chẵn thuộc $S$.

Vậy xác suất để số được chọn là số chẵn là $\dfrac{90}{210} = \dfrac{3}{7}$.

**★ Bài luyện tập.** *Gọi $Q$ là tập hợp tất cả các số tự nhiên gồm bốn chữ số phân biệt được chọn từ các chữ số $0; 1; 2; 3; 4; 5; 6; 7; 8$. Xác định số phần tử của $Q$. Chọn ngẫu nhiên một số từ $Q$, tính xác suất để:*
a) *Số được chọn là số lẻ.*
b) *Số được chọn chia hết cho $5$.*

### CÂU 9b.
*Cho số phức $z = 1 + \sqrt{3}i$. Viết dạng lượng giác của $z$. Tìm phần thực và phần ảo của số phức $w = (1+i)z^5$.*

**Hướng dẫn.** Ta có

$$z = 1 + \sqrt{3}i = 2\left(\frac{1}{2} + \frac{\sqrt{3}}{2}i\right) = 2\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right).$$

Suy ra $z^5 = 2^5\left(\cos\dfrac{5\pi}{3} + i\sin\dfrac{5\pi}{3}\right) = 32\left(\dfrac{1}{2} - \dfrac{i\sqrt{3}}{2}\right) = 16(1 - \sqrt{3}i)$.

Do đó $w = (1+i)z^5 = 16(1+i)(1-\sqrt{3}i) = 16(1+\sqrt{3}) + 16(1-\sqrt{3})i$.

Vậy số phức $w$ có phần thực là $16(1+\sqrt{3})$ và phần ảo là $16(1-\sqrt{3})$. $\blacksquare$

**★ Bài luyện tập.** *Viết dạng lượng giác của số phức $z$, biết rằng $z + \dfrac{1}{z} = 1$. Tìm phần thực và phần ảo của số phức $w = (1-i)\left(z^{2013} + \dfrac{1}{z^{2013}}\right)$.*
