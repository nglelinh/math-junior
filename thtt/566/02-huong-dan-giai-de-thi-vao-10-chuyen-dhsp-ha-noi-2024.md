---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh vào lớp 10, Trường THPT chuyên ĐHSP Hà Nội, môn Toán, năm học 2024 – 2025"
slug: "huong-dan-giai-de-thi-vao-10-chuyen-dhsp-ha-noi-2024"
section: "Chuẩn bị thi vào lớp 10 THPT"
author: "Nguyễn Thanh Hồng (GV THPT chuyên, ĐHSP Hà Nội) giới thiệu"
issue: 566
month: 8
year: 2024
magazine_pages: "8–11"
pages: "8–11"
lang: vi
permalink: /thtt/566/huong-dan-giai-de-thi-vao-10-chuyen-dhsp-ha-noi-2024/
---

## VÒNG 1

**Bài 1.**
a) *Cho $A = \sqrt{11 - 6\sqrt{2} } + \sqrt{11 + 6\sqrt{2} }$. Tìm giá trị của $A^3$.*

b) *Cho $b, c$ là hai số thực thỏa mãn $24b + c = -523$. Biết phương trình $x^2 + bx + c = 0$ có hai nghiệm là hai số nguyên dương. Tìm hai nghiệm đó.*

**Lời giải.**
a) Ta có:
$$A = \sqrt{(3 - \sqrt{2})^2} + \sqrt{(3 + \sqrt{2})^2} = 6 \Rightarrow A^3 = 6^3 = 216.$$

b) Gọi hai nghiệm của phương trình $x^2 + bx + c = 0$ (1) là $p, q$. Theo định lí Viète ta có $p + q = -b$ và $pq = c$. Từ đó:
$$24b + c = -523 \Leftrightarrow -24(p + q) + pq = -523 \Leftrightarrow (p - 24)(q - 24) = 53 = 1 \cdot 53 = (-1)(-53) \quad (*).$$
Không mất tính tổng quát, giả sử $p \le q \Rightarrow q - 24 \ge p - 24$ (**).

Từ (*) và (**) suy ra:
$$\begin{cases} p - 24 = 1 \\ q - 24 = 53 \end{cases} \quad \text{hoặc} \quad \begin{cases} p - 24 = -53 \\ q - 24 = -1 \end{cases} \text{ (loại vì } p, q > 0\text{)}.$$
Từ đó tính được $p = 25, q = 77$.

**Bài 2.** *Bạn Hạnh làm một ngôi sao 6 cánh có dạng hình phẳng tô đậm như hình bên theo cách sau: Trên tờ giấy, bạn vẽ đường tròn bán kính $2\text{ cm}$, ngoại tiếp một lục giác đều. Sau đó, mỗi cung nhỏ căng dây cung là một cạnh của lục giác đều được lấy đối xứng qua cạnh đó. Hình phẳng tô đậm giới hạn bởi 6 cung tròn vừa được vẽ tạo thành ngôi sao bạn định làm. Em hãy giúp bạn Hạnh tìm diện tích ngôi sao 6 cánh đó (lấy giá trị của $\pi$ là $3{,}14$ và giá trị của $\sqrt{3}$ là $1{,}73$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-02-1.svg' | relative_url }}" alt="Ngôi sao 6 cánh nội tiếp lục giác đều ABCDEG">
</figure>

**Lời giải.**
Hình tròn có bán kính bằng $2$ nên diện tích của hình tròn đó là $S_1 = \pi R^2 = 4\pi$ (đvdt).

Tam giác đều $OAB$ cạnh bằng $2$ nên $S_{OAB} = \dfrac{1}{2} \cdot 2 \cdot \dfrac{2\sqrt{3} }{2} = \sqrt{3}$.

Từ đó diện tích lục giác đều $ABCDEG$ là $S_{ABCDEG} = 6S_{OAB} = 6\sqrt{3}$.

Diện tích phần màu trắng là $S_2 = 2(S_1 - S_{ABCDEG}) \approx 4{,}36$.

Vậy diện tích hình ngôi sao 6 cánh là $S = S_1 - S_2 \approx 8{,}2\text{ (cm}^2\text{)}$.

**Bài 3.** *Cho tam giác $ABC$ cân tại $A$. Trên cạnh $BC$ lấy điểm $D$ sao cho $DB = 2DC$. Đường thẳng qua $D$ song song với $AC$ cắt cạnh $AB$ tại $E$. Đường thẳng qua $E$ song song với $BC$ cắt cạnh $AC$ tại $F$. Đường tròn ngoại tiếp tam giác $AEF$ cắt $AD$ tại $M$ ($M$ khác $A$).*
a) *Chứng minh tứ giác $BDME$ và tứ giác $CDMF$ là hai tứ giác nội tiếp.*
b) *Chứng minh $MB = 2MA$.*
c) *Chứng minh $\widehat{BMD} = 2\widehat{CMD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-02-2.svg' | relative_url }}" alt="Hình vẽ Bài 3 Vòng 1">
</figure>

**Lời giải.**
a) Tứ giác $AEMF$ nội tiếp nên $\widehat{AME} = \widehat{AFE}$. Do $EF \parallel BC$ nên $\widehat{AFE} = \widehat{ACB}$. Mà tam giác $ABC$ cân tại $A$ nên $\widehat{ACB} = \widehat{ABC}$, suy ra $\widehat{AME} = \widehat{ABC}$. Do đó tứ giác $BDME$ nội tiếp. Tương tự, tứ giác $CDMF$ nội tiếp.

b) *Cách 1.* Ta có $\widehat{EMA} = \widehat{EFA} = \widehat{ACB} = \widehat{EDB} = \widehat{EMB}$. Từ đó $ME$ là phân giác của góc $\widehat{AMB}$. Suy ra:
$$\frac{MA}{MB} = \frac{EA}{EB} = \frac{DC}{DB} = \frac{1}{2}.$$
Do đó $MB = 2MA$.

*Cách 2.* Ta có $\widehat{FAM} = \widehat{MDE} = \widehat{MBE}$; $\widehat{BEM} = \widehat{AFM}$. Từ đó $\triangle BEM \sim \triangle AFM$ (g.g). Do đó:
$$\frac{MA}{MB} = \frac{AF}{BE} = \frac{AE}{BE} = \frac{DC}{DB} = \frac{1}{2}.$$

c) Gọi $H$ là trung điểm của $BD$. Do tam giác $EBD$ cân tại $E$ nên $EH \perp BC$. Hơn nữa, $EF \parallel DH$ và $EF = DH$ nên $EFDH$ là hình chữ nhật. Từ đó, theo câu a) ta có:
$$\widehat{DMC} = \widehat{DFC} = \widehat{HED} = \frac{1}{2}\widehat{BED} = \frac{1}{2}\widehat{BMD}.$$
Vậy $\widehat{BMD} = 2\widehat{CMD}$.

**Bài 4.** *Tìm số thực $x$ sao cho các số $x + \sqrt{2024}$ và $\dfrac{185}{x} - \sqrt{2024}$ đều là các số nguyên.*

**Lời giải.**
Đặt $a = x + \sqrt{2024}$, $b = \dfrac{185}{x} - \sqrt{2024}$. Thế $x = a - \sqrt{2024}$ vào $b$, ta có:
$$b = \frac{185}{a - \sqrt{2024} } - \sqrt{2024} \Leftrightarrow (a - b)\sqrt{2024} = 2209 - ab.$$
Do $\sqrt{2024}$ là số vô tỷ và $a, b$ là các số hữu tỷ, suy ra $a - b = 0$ và $ab = 2209$. Từ đó suy ra $a = b = 47$ hoặc $a = b = -47$.

Do đó $x = 47 - \sqrt{2024}$ hoặc $x = -47 - \sqrt{2024}$.

**Bài 5.** *Cho $45$ số $a_1, a_2, \ldots, a_{45}$, mỗi số chỉ nhận một trong ba giá trị $0; 2; 3$. Biết rằng*
$$(a_1 - 2)^2 + (a_2 - 2)^2 + \cdots + (a_{45} - 2)^2 = 65$$
*và*
$$(a_1 - 3)^3 + (a_2 - 3)^3 + \cdots + (a_{45} - 3)^3 = -280.$$
*Hỏi trong $45$ số nói trên có bao nhiêu số bằng $0$?*

**Lời giải.**
Giả sử trong $45$ số $a_1, a_2, \ldots, a_{45}$ có $m$ số bằng $0$, $n$ số bằng $2$ và $p$ số bằng $3$. Từ giả thiết, ta có:
$$(a_1 - 2)^2 + (a_2 - 2)^2 + \cdots + (a_{45} - 2)^2 = (0 - 2)^2 m + (2 - 2)^2 n + (3 - 2)^2 p = 4m + p;$$
$$(a_1 - 3)^3 + (a_2 - 3)^3 + \cdots + (a_{45} - 3)^3 = (0 - 3)^3 m + (2 - 3)^3 n + (3 - 3)^3 p = -27m - n.$$
Vậy $m + n + p = 45$, $4m + p = 65$, $27m + n = 280$. Từ đó tính được $m = 10$. Vậy trong $45$ số đã cho có $10$ số bằng $0$.

## VÒNG 2

**Bài 1.**
a) *Cho hai số thực $a, b$ thỏa mãn các điều kiện sau: $|a| < 2024$, $|b| < 2024$ và*
$$\sqrt{a + 2024} + \sqrt{2025 - a} - \sqrt{2024 - a} = \sqrt{b + 2024} + \sqrt{2025 - b} - \sqrt{2024 - b}.$$
*Tính giá trị của biểu thức $M = a^{2024} + a^{2025} - b^{2024} - b^{2025}$.*

b) *Tồn tại hay không các số hữu tỉ dương $a, b$ sao cho $\sqrt{a} + \sqrt{b} = \sqrt{\sqrt{2024} }$?*

**Lời giải.**
a) Điều kiện ở đề bài tương đương với:
$$(\sqrt{a + 2024} - \sqrt{b + 2024}) + (\sqrt{2025 - a} - \sqrt{2025 - b}) + (\sqrt{2024 - b} - \sqrt{2024 - a}) = 0$$
$$\Leftrightarrow (a - b)\left[\frac{1}{\sqrt{a + 2024} + \sqrt{b + 2024} } - \frac{1}{\sqrt{2025 - a} + \sqrt{2025 - b} } + \frac{1}{\sqrt{2024 - b} + \sqrt{2024 - a} }\right] = 0.$$
Vì biểu thức trong ngoặc vuông luôn dương, suy ra $a = b$, do đó $M = 0$.

b) Giả sử tồn tại các số hữu tỉ dương $a, b$ sao cho $\sqrt{a} + \sqrt{b} = \sqrt{\sqrt{2024} }$. Ta có:
$$\sqrt{a} + \sqrt{b} = \sqrt{\sqrt{2024} } \Leftrightarrow a + b + 2\sqrt{ab} = \sqrt{2024} \Leftrightarrow a + b = \sqrt{2024} - 2\sqrt{ab} \quad (*).$$
*Cách 1.* Bình phương hai vế của (*), biến đổi ta được:
$$\sqrt{2024} = \frac{2024 + (a + b)^2 - 4ab}{2(a + b)} \quad (1).$$
Dễ thấy $\text{VT}(1)$ là số vô tỷ, trong khi $\text{VP}(1)$ là số hữu tỉ, vô lý.

*Cách 2.* Sử dụng bổ đề (bạn đọc tự chứng minh): Nếu $x, y$ là hai số hữu tỉ phân biệt không âm sao cho $\sqrt{x} - \sqrt{y}$ là số hữu tỉ thì $\sqrt{x}$ và $\sqrt{y}$ đều là các số hữu tỉ.

Từ (*) ta thấy $\sqrt{2024} - 2\sqrt{ab} \neq 0$, áp dụng bổ đề suy ra $\sqrt{2024}$ là số hữu tỷ, vô lý.

Vậy không tồn tại $a, b$ hữu tỉ thỏa mãn yêu cầu bài toán.

**Bài 2.** *Giả sử ta có quy tắc $*$ mà với mỗi cặp số nguyên dương $(a; b)$, ta luôn xác định được chỉ một số nguyên dương tương ứng kí hiệu là $a * b$, sao cho ba điều kiện sau được thỏa mãn:*
i) *$a * a = a$ với mọi số nguyên dương $a$;*
ii) *$a * b = b * a$ với mọi số nguyên dương $a$ và $b$;*
iii) *$a * b = (a - b) * b$ với mọi số nguyên dương $a$ và $b$ mà $a > b$.*

a) *Tính giá trị của $16 * 2024$.*
b) *Hãy chỉ ra một quy tắc $*$ thỏa mãn ba điều kiện trên.*

**Lời giải.**
a) Ta có:
$$16 * 2024 = 2024 * 16 = (2024 - 16) * 16 = (2024 - 2 \cdot 16) * 16 = \cdots = (2024 - 126 \cdot 16) * 16 = 8 * 16 = 16 * 8 = 8 * 8 = 8.$$

b) Quy tắc $a * b = \text{ƯCLN}(a, b)$ thỏa mãn yêu cầu bài toán.

*Nhận xét.* Có thể chứng minh ngược lại, quy tắc $*$ thỏa mãn yêu cầu bài toán khi và chỉ khi $a * b = \text{ƯCLN}(a, b)$.

**Bài 3.** *Cho đường tròn $(O; R)$ và dây cung $BC$ cố định không đi qua tâm $O$. Điểm $A$ di động trên $(O; R)$ sao cho tam giác $ABC$ nhọn và $AB \neq AC$. Các đường cao $AD, BE, CF$ của tam giác $ABC$ cắt nhau tại điểm $H$. Đường thẳng $EF$ cắt $(O; R)$ tại hai điểm $P$ và $Q$ (điểm $F$ nằm giữa hai điểm $P$ và $E$). Gọi $M$ là trung điểm của cạnh $BC$. Chứng minh:*
a) $AP^2 = AQ^2 = AH \cdot AD$.
b) *Bốn điểm $P, Q, M, D$ cùng thuộc một đường tròn $(\omega)$.*
c) *Tâm $I$ của đường tròn $(\omega)$ chạy trên một đường tròn cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-02-3.svg' | relative_url }}" alt="Hình vẽ Bài 3 Vòng 2">
</figure>

**Lời giải.**
a) Tứ giác $BCEF$ nội tiếp nên $\widehat{AFQ} = \widehat{ACB}$. Suy ra $\widehat{AFP} = 180^\circ - \widehat{ACB} = \widehat{APB}$. Suy ra $\triangle AFP \sim \triangle APB$ (g.g), dẫn đến $AP^2 = AF \cdot AB$.

Lại có $\triangle AFH \sim \triangle ADB$, dẫn đến $AF \cdot AB = AH \cdot AD$. Do đó $AP^2 = AH \cdot AD$. Tương tự, $AQ^2 = AP^2 = AH \cdot AD$.

b) Gọi $S$ là giao điểm của $PQ$ và $BC$. Sử dụng phương tích, để ý rằng $EFDM$ nội tiếp đường tròn Euler của $\triangle ABC$, ta có:
$$SP \cdot SQ = SB \cdot SC = SE \cdot SF = SD \cdot SM.$$
Từ đó $SP \cdot SQ = SD \cdot SM$, suy ra bốn điểm $P, D, M, Q$ cùng thuộc một đường tròn.

c) Vì $I$ thuộc trung trực của $PQ$ nên $I$ thuộc $OA$. Do $I$ thuộc trung trực của $MD$ nên $I$ thuộc đường trung bình hình thang $ADMO$. Do đó $I$ là trung điểm của $OA$. Suy ra $OI = \dfrac{R}{2}$. Vậy $I$ thuộc đường tròn tâm $O$, bán kính $\dfrac{R}{2}$.

**Bài 4.** *Với $n \in \mathbb{N}^*$, ta đặt $f(n)$ là tổng các chữ số của số $3n^2 + n + 1$. (Ví dụ: với $n = 3$ thì $3n^2 + n + 1 = 31$ và $f(3) = 4$). Tìm giá trị nhỏ nhất có thể của $f(n)$ ($n \in \mathbb{N}^*$).*

**Lời giải.**
Dễ thấy $3n^2 + n + 1 = 2n^2 + n(n + 1) + 1$ là số lẻ nên có hàng đơn vị khác $0$. Mà $3n^2 + n + 1 > 1$ nên $f(n) \ge 2$.

Nếu $f(n) = 2$ thì $3n^2 + n + 1 = \overline{10\cdots01}$, trong đó chữ số đầu và chữ số cuối bằng $1$, các chữ số còn lại (nếu có) phải bằng $0$. Do đó $3n^2 + n + 1 = 10^k + 1$, hay $n(3n + 1) = 10^k$. Vì $(n, 3n + 1) = 1$ nên ta có các trường hợp sau:
- **TH1:** $n = 1, 3n + 1 = 10^k \Rightarrow 4 = 10^k$ (vô lý).
- **TH2:** $n = 2^k, 3n + 1 = 5^k \Rightarrow 3 \cdot 2^k + 1 = 5^k$.
  - Nếu $k = 1$ thì $3 \cdot 2 + 1 = 5$ (vô lý).
  - Nếu $k \ge 2$ thì $5^k > 4^k \ge 4 \cdot 2^k = 3 \cdot 2^k + 2^k > 3 \cdot 2^k + 1$ (vô lý).

Vậy $f(n) \ge 3$. Mặt khác, $f(8) = 3$ (vì $3 \cdot 8^2 + 8 + 1 = 201$). Do đó giá trị nhỏ nhất của $f(n)$ là $3$.

**Bài 5.** *Cho bảng vuông kích thước $8 \times 8$ được chia thành $8$ hàng, $8$ cột, $64$ ô vuông đơn vị có cùng kích thước. Ta lát kín bảng đó bằng các domino màu đen và domino màu trắng (mỗi domino như thế là hình gồm $2$ ô vuông đơn vị có chung cạnh) thỏa mãn điều kiện sau:*
i) *Mỗi domino phủ đúng $2$ ô vuông đơn vị của bảng;*
ii) *Hai domino không cùng phủ một ô vuông đơn vị của bảng;*
iii) *Mọi hình vuông $4$ ô vuông đơn vị của bảng đều có ít nhất một ô vuông đơn vị được phủ bởi một domino màu đen.*

*Tìm số nguyên dương $k$ nhỏ nhất sao cho tồn tại một cách lát bảng ban đầu thỏa mãn ba điều kiện trên mà trong cách lát đó ta sử dụng đúng $k$ domino màu đen.*

**Lời giải.**
Ta đánh dấu $\times$ vào một số ô vuông đơn vị của bảng đã cho như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-02-4.svg' | relative_url }}" alt="Đánh dấu bảng 8x8 để tách 9 hình vuông 2x2 rời nhau">
</figure>

Phần còn lại gồm các ô vuông đơn vị không được đánh dấu là hợp của $9$ hình vuông $2 \times 2$. Kí hiệu các hình vuông này là $H_1, H_2, \ldots, H_9$.

Xét một cách lát thỏa mãn yêu cầu, dễ thấy mỗi hình vuông $H_i$ đều phải có $1$ domino đen phủ ít nhất $1$ ô vuông đơn vị của nó. Do đó tổng số domino đen không nhỏ hơn $9$.

Ta chỉ ra một cách lát với $9$ domino màu đen và $23$ domino màu trắng thỏa mãn đề bài, từ đó suy ra giá trị nhỏ nhất của $k$ là $9$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-02-5.svg' | relative_url }}" alt="Cách lát bảng 8x8 với 9 domino màu đen">
</figure>
