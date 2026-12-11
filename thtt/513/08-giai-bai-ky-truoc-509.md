---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/509 – T12/509, L1/509 – L2/509)"
slug: 08-giai-bai-ky-truoc-509
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 513
month: 3
year: 2020
magazine_pages: "24–32"
lang: vi
permalink: /thtt/513/08-giai-bai-ky-truoc-509/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa chuyên mục Giải bài kỳ trước — Số 513">
  <figcaption>Chuyên mục Giải bài kỳ trước — Giải các bài T1/509 – T12/509 và L1/509 – L2/509</figcaption>
</figure>

## Bài T1/509 (Lớp 6)

**Đề bài.** So sánh hai số
$$A = \frac{1}{5} + \frac{2}{5^2} + \frac{3}{5^3} + \dots + \frac{2018}{5^{2018}}, \qquad B = \frac{2018}{2019}.$$

**Lời giải.** Từ $\dfrac{4}{5^n} = \dfrac{5-1}{5^n} = \dfrac{1}{5^{n-1}} - \dfrac{1}{5^n}$ (1) ta suy ra $\dfrac{4n}{5^n} = \dfrac{n}{5^{n-1}} - \dfrac{n}{5^n}$ (2). Áp dụng (2) cho $n = 1, 2, \dots, 2018$:
$$4A = \sum_{n=1}^{2018} \left(\frac{n}{5^{n-1}} - \frac{n}{5^n}\right) = 1 + \frac{1}{5} + \frac{1}{5^2} + \dots + \frac{1}{5^{2017}} - \frac{2018}{5^{2018}} = 1 + C - \frac{2018}{5^{2018}} < 1 + C,$$
trong đó $C = \dfrac{1}{5} + \dfrac{1}{5^2} + \dots + \dfrac{1}{5^{2017}}$. Tương tự, dùng (1) cho $n = 1, \dots, 2017$ được
$$4C = \sum_{n=1}^{2017}\left(\frac{1}{5^{n-1}} - \frac{1}{5^n}\right) = 1 - \frac{1}{5^{2017}} < 1.$$
Suy ra $16A < 4 + 4C < 5 \Rightarrow A < \dfrac{5}{16} < \dfrac{15}{16} = 1 - \dfrac{1}{16} < 1 - \dfrac{1}{2019} = \dfrac{2018}{2019} = B$. Vậy $A < B$.

*Nhận xét (Nguyễn Việt Hải):* Có thể mở rộng so sánh $3A$ với $B$. Nhiều học sinh ở Vĩnh Phúc, Nghệ An, Sóc Trăng gửi lời giải đúng.

## Bài T2/509 (Lớp 7)

**Đề bài.** Điểm $P$ nằm trong tam giác $ABC$ thỏa mãn $\widehat{PBC} = 30^\circ$, $\widehat{PBA} = 8^\circ$ và $\widehat{PAB} = \widehat{PAC} = 22^\circ$. Tính $\widehat{APC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/figures/fig-08-t2.svg' | relative_url }}" alt="Hình vẽ giải bài T2/509">
  <figcaption>Hình vẽ lời giải Bài T2/509</figcaption>
</figure>

**Lời giải** *(theo Nguyễn Quỳnh Chi, THCS Lâm Thao, Phú Thọ).* Vẽ $\triangle ABQ$ cân tại $A$ với đường cao $AH$, gọi $D = AH \cap BC$. Vì $\widehat{BPH}$ là góc ngoài của $\triangle APB$ nên $\widehat{BPH} = 22^\circ + 8^\circ = 30^\circ$. Do $\widehat{BPD} = \widehat{PBD} = 30^\circ$, ta có $\widehat{BDP} = 120^\circ$.
Mặt khác $\triangle ABQ$ cân tại $A$ có $\widehat{BAQ} = 44^\circ$ nên $\widehat{ABQ} = \widehat{AQB} = 68^\circ$, suy ra $\widehat{DBQ} = 30^\circ$ và $\widehat{PBQ} = 60^\circ$.
Trong $\triangle BPQ$, $PH$ vừa là đường cao vừa là trung tuyến nên $\triangle BPQ$ cân, lại có $\widehat{PBQ} = 60^\circ$ nên $\triangle BPQ$ đều, suy ra $BP = BQ$.
Xét $\triangle BPC$ và $\triangle BQC$: có $BP = BQ$, $\widehat{PBC} = \widehat{QBC} = 30^\circ$, $BC$ chung nên $\triangle BPC = \triangle BQC$ (c.g.c), suy ra $\widehat{BPC} = \widehat{BQC} = 68^\circ$.
Từ đó $\widehat{APC} = 360^\circ - \widehat{APB} - \widehat{BPC} = 360^\circ - 150^\circ - 68^\circ = 142^\circ$.

*Nhận xét (Nguyễn Thị Thùy Linh):* Nhiều bạn ở Phú Thọ, Sóc Trăng, Nghệ An, Quảng Trị giải đúng bài này.

## Bài T3/509

**Đề bài.** Giải phương trình với $x > 0$:
$$\frac{1}{5x^2 - x + 3} + \frac{1}{5x^2 + x + 7} + \frac{1}{5x^2 + 3x + 13} + \frac{1}{5x^2 + 5x + 21} = \frac{4}{x^2 + 6x + 5}.$$

**Lời giải.** Với mọi $x > 0$, ta phân tích các mẫu thức:
- $5x^2 - x + 3 = (2x-1)^2 + (x+1)(x+2) \ge (x+1)(x+2) > 0$,
- $5x^2 + x + 7 = (2x-1)^2 + (x+2)(x+3) \ge (x+2)(x+3) > 0$,
- $5x^2 + 3x + 13 = (2x-1)^2 + (x+3)(x+4) \ge (x+3)(x+4) > 0$,
- $5x^2 + 5x + 21 = (2x-1)^2 + (x+4)(x+5) \ge (x+4)(x+5) > 0$.

Do đó vế trái thỏa mãn
$$\text{VT} \le \frac{1}{(x+1)(x+2)} + \frac{1}{(x+2)(x+3)} + \frac{1}{(x+3)(x+4)} + \frac{1}{(x+4)(x+5)} = \frac{1}{x+1} - \frac{1}{x+5} = \frac{4}{x^2 + 6x + 5} = \text{VP}.$$
Đẳng thức xảy ra khi và chỉ khi $(2x-1)^2 = 0 \Leftrightarrow x = \dfrac{1}{2}$ (thỏa mãn $x > 0$). Vậy phương trình có nghiệm duy nhất $x = \dfrac{1}{2}$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Cần chú ý điều kiện $x > 0$ để hai vế dương khi lấy nghịch đảo bất đẳng thức. Tuyên dương các bạn có lời giải chặt chẽ từ Hưng Yên, Hà Nội, Phú Thọ, Quảng Trị.

## Bài T4/509

**Đề bài.** Cho hình vuông $ABCD$ cạnh $a$. Lấy $M \in AD$, $N \in CD$ sao cho $MD + DN = a$. Gọi $E = BN \cap AD$ và $F = BM \cap CD$. Chứng minh $ME^2 - NE^2 + NF^2 - MF^2 = 2a^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/figures/fig-08-t4.svg' | relative_url }}" alt="Hình vẽ giải bài T4/509">
  <figcaption>Hình vẽ lời giải Bài T4/509</figcaption>
</figure>

**Lời giải.** Áp dụng định lí Pythagoras cho hai tam giác vuông $DNE$ và $DMF$:
$$ME^2 - NE^2 + NF^2 - MF^2 = (MD + DE)^2 + (ND + DF)^2 - NE^2 - MF^2 = 2MD\cdot DE + 2ND\cdot DF.$$
Vì $MD + DN = a$, ta có $MD = NC$ và $AM = DN$. Khi đó:
$$2MD\cdot DE = 2CN\cdot DE = 4S_{\triangle CNE}, \qquad 2ND\cdot DF = 2AM\cdot DF = 4S_{\triangle AMF}.$$
Theo tính chất hình thang $BCED$ và $BAFD$, ta có $S_{\triangle CNE} = S_{\triangle BND}$ và $S_{\triangle AMF} = S_{\triangle BMD}$. Hơn nữa $DN = AM \Rightarrow S_{\triangle BND} = S_{\triangle BMA}$ và $DM = CN \Rightarrow S_{\triangle BMD} = S_{\triangle BNC}$. Do đó:
$$ME^2 - NE^2 + NF^2 - MF^2 = 2(S_{\triangle BND} + S_{\triangle BMA} + S_{\triangle BMD} + S_{\triangle BNC}) = 2S_{ABCD} = 2a^2.$$

*Nhận xét (Nguyễn Thanh Hồng):* Nhiều học sinh ở Phú Thọ, Hưng Yên, Nghệ An, Vĩnh Phúc, Hà Nội, Quảng Trị có lời giải tốt.

## Bài T5/509

**Đề bài.** Với $a, b, c > 0$, tìm giá trị nhỏ nhất của
$$P = \frac{a}{\sqrt[3]{a} + \sqrt[3]{bc}} + \frac{b}{\sqrt[3]{b} + \sqrt[3]{ca}} + \frac{c}{\sqrt[3]{c} + \sqrt[3]{ab}} + \frac{9\sqrt[3]{(a+1)(b+1)(c+1)}}{4(a+b+c)}.$$

**Lời giải.** Khai triển $(a+1)(b+1)(c+1) = a + bc + (abc + b + c) + (ab + ca + 1)$. Dùng bất đẳng thức AM–GM cho hai bộ ba số dương:
$$abc + b + c \ge 3\sqrt[3]{ab^2c^2}, \qquad ab + ca + 1 \ge 3\sqrt[3]{a^2bc}.$$
Suy ra $(a+1)(b+1)(c+1) \ge a + bc + 3\sqrt[3]{ab^2c^2} + 3\sqrt[3]{a^2bc} = (\sqrt[3]{a} + \sqrt[3]{bc})^3$, tức là
$$\sqrt[3]{a} + \sqrt[3]{bc} \le \sqrt[3]{(a+1)(b+1)(c+1)}.$$
Tương tự cho hai mẫu thức còn lại và cộng vế theo vế, ta thu được
$$P \ge \frac{a+b+c}{\sqrt[3]{(a+1)(b+1)(c+1)}} + \frac{9\sqrt[3]{(a+1)(b+1)(c+1)}}{4(a+b+c)} \ge 2\sqrt{\frac{9}{4}} = 3.$$
Đẳng thức đạt tại $a = b = c = 1$. Vậy $\min P = 3$.

*Nhận xét (Nguyễn Anh Dũng):* Bất đẳng thức phụ trên là trường hợp riêng của bất đẳng thức tổng quát $\sqrt[3]{abc} + \sqrt[3]{xyz} \le \sqrt[3]{(a+x)(b+y)(c+z)}$. Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Hà Nội, Sóc Trăng, Hà Tĩnh.

## Bài T6/509

**Đề bài.** Cho $a, b, c, d > 0$ thỏa mãn $\dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{cd} + \dfrac{1}{ad} = 1$. Chứng minh
$$\frac{abcd}{8} + 2 \ge \sqrt{(a+c)\left(\frac{1}{a} + \frac{1}{c}\right)} + \sqrt{(b+d)\left(\frac{1}{b} + \frac{1}{d}\right)}.$$

**Lời giải.** Nhân hai vế giả thiết với $abcd$ được $abcd = (a+c)(b+d)$. Biến đổi vế phải và áp dụng AM–GM:
$$\sqrt{(a+c)\left(\frac{1}{a} + \frac{1}{c}\right)} + \sqrt{(b+d)\left(\frac{1}{b} + \frac{1}{d}\right)} = \frac{a+c}{\sqrt{ac}} + \frac{b+d}{\sqrt{bd}} = \frac{(a+c)\sqrt{bd} + (b+d)\sqrt{ac}}{\sqrt{abcd}}.$$
Vì $\sqrt{bd} \le \dfrac{b+d}{2}$ và $\sqrt{ac} \le \dfrac{a+c}{2}$, biểu thức trên không vượt quá
$$\frac{(a+c)\frac{b+d}{2} + (b+d)\frac{a+c}{2}}{\sqrt{abcd}} = \frac{(a+c)(b+d)}{\sqrt{abcd}} = \sqrt{abcd} = 2\sqrt{\frac{abcd}{8}\cdot 2} \le \frac{abcd}{8} + 2.$$
Đẳng thức xảy ra khi và chỉ khi $c = a$ và $b = d = \dfrac{4}{a}$ với $a > 0$ tùy ý.

*Nhận xét (Nguyễn Minh Đức):* Các bạn ở Hưng Yên, Hà Nội, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Tiền Giang giải đúng và chỉ rõ điều kiện dấu bằng.

## Bài T7/509

**Đề bài.** Giải hệ phương trình thực
$$\begin{cases} x^3 + 2y^3 = 2x^2 + z^2 & (1) \\ 2x^3 + 3x^2 = 3y^3 + 2z^2 + 7 & (2) \\ x^3 + x^2 + y^2 + 2xy = 2xz + 2yz + 2 & (3). \end{cases}$$

**Lời giải.** Lấy $(2) - 2\times(1)$ thu được $x^2 - y^3 = 1$ (4). Thay (4) vào (1) được $x^3 - z^2 = 2$ (5).
Phương trình (3) tương đương $x^3 - z^2 + (x+y-z)^2 = 2$, kết hợp (5) suy ra $x + y - z = 0$ (6).
Từ (5) có $x^3 = z^2 + 2 \ge 2 \Rightarrow x \ge \sqrt[3]{2}$, suy ra từ (4) rằng $y^3 = x^2 - 1 > 0 \Rightarrow y = \sqrt[3]{x^2 - 1} > 0$, và từ (6) có $z = x + y > 0 \Rightarrow z = \sqrt{x^3 - 2}$. Thay vào (6):
$$x + \sqrt[3]{x^2 - 1} - \sqrt{x^3 - 2} = 0 \iff \left(\sqrt[3]{x^2-1} - 2\right) - \left(\sqrt{x^3-2} - (x+2)\right) = 0.$$
Trục căn thức và nhóm nhân tử chung $(x - 3)$:
$$(x-3)\left[\frac{x+3}{\left(\sqrt[3]{x^2-1}+1\right)^2 + 3} - \frac{x^2 + 2x + 2}{\sqrt{x^3-2} + x + 2}\right] = 0.$$
Ta thấy $x = 3$ là nghiệm. Với mọi $x \ge \sqrt[3]{2}$, phân thức thứ nhất nhỏ hơn $1$ (tương đương $\sqrt{x}(\sqrt{x}-1)(x+3) > 0$, đúng), còn phân thức thứ hai lớn hơn $1$ (tương đương $x^4 + x^3 + x^2 + 2 > 0$, đúng), nên phương trình còn lại vô nghiệm. Vậy hệ có nghiệm duy nhất $(x; y; z) = (3; 2; 5)$.

*Nhận xét (Trần Hữu Nam):* Có thể giải tiếp (4)–(6) bằng phương trình đa thức theo $y$, đưa về $(y-2)(y^8 + 2y^7 + 2y^5 + 6y^4 + 3y^3 + 3y^2 + 4y + 4) = 0 \Rightarrow y = 2$. Rất nhiều bạn trên cả nước gửi lời giải ngắn gọn, chặt chẽ.

## Bài T8/509

**Đề bài.** Cho $\triangle ABC$ nội tiếp $(O)$; $BO, CO$ cắt đường cao $AD$ lần lượt tại $E, F$. Gọi $I, J$ là tâm các đường tròn $(ACF), (ABE)$. Lấy $K \in AB$, $H \in AC$ sao cho $JK \parallel AO \parallel IH$. Giả sử $IJ$ cắt $AB, AC$ tại $M, N$. Chứng minh giao điểm của $MH$ và $NK$ nằm trên đường trung bình đối diện góc $A$ của $\triangle ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/figures/fig-08-t8.svg' | relative_url }}" alt="Hình vẽ giải bài T8/509">
  <figcaption>Hình vẽ lời giải Bài T8/509</figcaption>
</figure>

**Lời giải.** Gọi $S = MH \cap NK$, và $P, Q$ là trung điểm $AB, AC$. Khi đó $I, O, Q$ thẳng hàng và $J, P, O$ thẳng hàng.
Ta có $\widehat{BAF} = \widehat{OAC} = \widehat{OCA} = \widehat{ACF}$, suy ra $AB$ tiếp xúc với $(I)$, nên $AB \perp AI$. Lại có $OP \perp AB \Rightarrow OJ \perp AB \Rightarrow OJ \parallel AI$. Tương tự $OI \parallel AJ$, nên tứ giác $AIOJ$ là hình bình hành.
Gọi $R = OA \cap IJ$ thì $RA = RO$. Do $AO \parallel IH$, chùm điều hòa cho $(IH, IN, IQ, IA) = -1 \Rightarrow (HNQA) = -1$. Tương tự $(KMPA) = -1$.
Suy ra $(AMPK) = (AHQN) = -1$, dẫn tới $MH, PQ, KN$ đồng quy tại $S$, hay $S \in PQ$ (đpcm).

*Nhận xét (Hồ Quang Vinh):* Bài toán vận dụng trực tiếp hàng điểm và chùm điểm điều hòa cơ bản; nhiều học sinh chuyên Toán trên toàn quốc giải tốt.

## Bài T9/509

**Đề bài.** Giải phương trình
$$8^x + 27^{\frac{1}{x}} + 2^{x+1}\cdot 3^{\frac{x+1}{x}} + 2^x\cdot 3^{\frac{2x+1}{x}} = 125.$$

**Lời giải** *(theo Nguyễn Ái Huyền Trang, THPT chuyên Quốc học Huế).* Điều kiện $x \ne 0$. Đặt $a = 2^x > 0$ và $b = 3^{1/x} > 0$, phương trình trở thành
$$a^3 + b^3 + 15ab - 125 = 0 \iff (a+b-5)\left(a^2 - ab + b^2 + 5a + 5b + 25\right) = 0.$$
Vì $a^2 - ab + b^2 + 5a + 5b + 25 = \dfrac{1}{2}\left[(a-b)^2 + (a+5)^2 + (b+5)^2\right] > 0$ (do $a, b > 0$), nên ta chỉ có $a + b = 5$, hay
$$2^x + 3^{\frac{1}{x}} = 5.$$
Với $x < 0$ thì $2^x + 3^{1/x} < 1 + 1 = 2 < 5$, nên phương trình chỉ có thể có nghiệm dương. Xét $f(x) = 2^x + 3^{1/x} - 5$ trên $(0; +\infty)$:
$$f'(x) = 2^x \ln 2 - \frac{\ln 3}{x^2} 3^{\frac{1}{x}}, \qquad f''(x) = 2^x (\ln 2)^2 + \frac{2\ln 3}{x^3}3^{\frac{1}{x}} + \frac{(\ln 3)^2}{x^4}3^{\frac{1}{x}} > 0.$$
Vì $f$ lồi ngặt trên $(0; +\infty)$ nên $f(x) = 0$ có tối đa 2 nghiệm dương. Thử trực tiếp thấy $x_1 = 1$ và $x_2 = \log_2 3$ là hai nghiệm duy nhất.

*Nhận xét (Vũ Đình Hòa):* Nhiều bạn giải thiếu nghiệm $x = \log_2 3$; một số học sinh ở Huế, Cần Thơ, Hà Nội, Vĩnh Phúc tìm đủ cả hai nghiệm.

## Bài T10/509

**Đề bài.** Kí hiệu $\{x\} = x - [x]$. Xét dãy $u_n = \left\{\dfrac{2^{2n+1} + n^2 + n + 2}{2^{n+1} + 2}\right\}$. Hỏi có bao nhiêu số hạng thỏa mãn $\dfrac{2526 \cdot 2^{n-99}}{2^n + 1} \le u_n \le \dfrac{23}{65}$?

**Lời giải** *(theo Phạm Hoàng Hiệp, Vĩnh Phúc và Đỗ Xuân Trọng, Hà Nội).* Ta viết
$$u_n = \left\{2^n - 1 + \frac{n^2 + n + 4}{2^{n+1} + 2}\right\} = \left\{\frac{n^2 + n + 4}{2^{n+1} + 2}\right\}.$$
Với $n = 1, 2$ thì $u_1 = u_2 = 0$ (không thỏa mãn). Với $n \ge 3$, quy nạp cho $2^{n+1} \ge n^2 + n + 4$, nên $0 < \dfrac{n^2+n+4}{2^{n+1}+2} < 1$ và $u_n = \dfrac{n^2+n+4}{2^{n+1}+2}$. Bất đẳng thức đề bài tương đương
$$1263 \cdot 2^{n-97} \le n^2 + n + 4 \le \frac{46(2^n + 1)}{65}. \quad (*)$$
Bằng quy nạp và kiểm tra trực tiếp ta có:
1. Với $n \ge 7$ thì $\dfrac{46\cdot 2^n}{65} > n^2 + n + 4$; với $n = 6$ thì dấu bằng xảy ra; với $n < 6$ thì bất đẳng thức phải sai.
2. Với $n \ge 101$ thì $1263\cdot 2^{n-97} > n^2 + n + 4$.
3. Với $n \le 86$, do $2^{11} > 1263$ nên $1263\cdot 2^{n-97} < n^2 + n + 4$; kiểm tra trực tiếp cho $87 \le n \le 100$ thấy bất đẳng thức trái đều đúng.

Vậy $(*)$ đúng khi và chỉ khi $6 \le n \le 100$, có tất cả **95** số hạng thỏa mãn.

*Nhận xét (Đặng Hùng Thắng):* Ngoài hai bạn nêu trên còn có bạn ở Nghệ An và Quảng Trị gửi lời giải đúng.

## Bài T11/509

**Đề bài.** Tìm tất cả hàm số $f: \mathbb{N}^* \to \mathbb{R} \setminus \{0\}$ sao cho
$$f(1) + f(2) + \dots + f(n) = \frac{f(n)f(n+1)}{2}, \quad \forall n \in \mathbb{N}^*. \quad (1)$$

**Lời giải.** Đặt $f(1) = a \ne 0$. Thay $n = 1$ vào (1) cho $f(1) = \dfrac{f(1)f(2)}{2} \Rightarrow f(2) = 2$.
Lấy (1) tại $n+1$ trừ đi (1) tại $n$:
$$f(n+1) = \frac{f(n+1)f(n+2) - f(n)f(n+1)}{2} \iff f(n+2) - (n+2) = f(n) - n, \quad \forall n \in \mathbb{N}^*.$$
Suy ra dãy $g(n) = f(n) - n$ tuần hoàn chu kì 2. Kết hợp $f(1) = a$ và $f(2) = 2$, ta được
$$f(n) = \begin{cases} n & \text{nếu } n \text{ chẵn,} \\ n - 1 + a & \text{nếu } n \text{ lẻ,} \end{cases}$$
với điều kiện $f(n) \ne 0\ \forall n \in \mathbb{N}^* \iff a \in \mathbb{R} \setminus \{0, -2, -4, -6, \dots\}$.

*Nhận xét (Nguyễn Văn Mậu):* Nhiều bạn quên loại các giá trị $a \in \{0, -2, -4, \dots\}$ từ điều kiện $f(n) \ne 0$.

## Bài T12/509

**Đề bài.** Cho $\triangle ABC$ có $AB + AC = 2BC$ và $I_a$ là tâm đường tròn bàng tiếp góc $A$. Đường tròn $(A, AI_a)$ cắt $BC$ tại $E$ (thuộc tia $CB$) và $F$ (thuộc tia $BC$). Đường tròn $(EBI_a)$ cắt $AB$ tại $M$, đường tròn $(FCI_a)$ cắt $AC$ tại $N$. Chứng minh $BCNM$ vừa nội tiếp vừa ngoại tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/figures/fig-08-t12.svg' | relative_url }}" alt="Hình vẽ giải bài T12/509">
  <figcaption>Hình vẽ lời giải Bài T12/509</figcaption>
</figure>

**Lời giải.** Gọi $I$ là tâm nội tiếp $\triangle ABC$ và $D = AI \cap BC$. Theo tính chất đường phân giác:
$$\frac{BA}{BD} = \frac{IA}{ID} = \frac{CA}{CD} = \frac{BA + CA}{BC} = 2.$$
Vì $BI, BI_a$ là phân giác trong và ngoài của $\widehat{ABD}$ nên $\dfrac{I_a A}{I_a D} = \dfrac{BA}{BD} = 2$. Kết hợp $AE = AI_a$ và định lí sin:
$$\frac{\sin\widehat{ADE}}{\sin\widehat{AED}} = \frac{AE}{AD} = \frac{I_a A}{I_a A - I_a D} = 2 = \frac{BA}{BD} = \frac{\sin\widehat{BDA}}{\sin\widehat{BAD}}.$$
Do $\widehat{ADE} = \widehat{BDA}$ và $\widehat{AED} + \widehat{BAD} < 180^\circ$, suy ra $\widehat{AED} = \widehat{BAD}$, tức là $DA$ tiếp xúc với $(ABE)$. Mặt khác $\dfrac{AD}{I_a D} = 1$, nên $DI_a^2 = DA^2 = DB\cdot DE$, suy ra $AI_a$ tiếp xúc với $(EBI_a)$. Tương tự $AI_a$ tiếp xúc với $(FCI_a)$.
Từ đó $\overline{AB}\cdot\overline{AM} = AI_a^2 = \overline{AC}\cdot\overline{AN}$, nên $BCNM$ là tứ giác nội tiếp (1).
Ngoài ra $BICI_a$ nội tiếp và $CI$ là phân giác $\widehat{ACB}$ nên
$$\widehat{BMN} = \widehat{ACB} = 2\widehat{ICB} = 2\widehat{II_a B} = 2\widehat{BMI_a},$$
chứng tỏ $MI_a$ là phân giác $\widehat{BMN}$. Vì $BI_a, CI_a$ cũng là phân giác của $\widehat{MBC}, \widehat{NCB}$ nên $BCNM$ ngoại tiếp đường tròn tâm $I_a$ (2). Từ (1) và (2) suy ra đpcm.

*Nhận xét (Nguyễn Minh Hà):* Nhiều bạn ở Bắc Ninh, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Bình Định giải đúng.

## Bài L1/509

**Đề bài.** Nguồn âm điểm $O$ phát âm đẳng hướng công suất không đổi trong môi trường không hấp thụ. Tại điểm $A$ cách nguồn khoảng $d$, mức cường độ âm là $50\text{ dB}$. Đi theo hai tia $Ax, Ay$ thì mức cường độ âm cực đại đo được lần lượt là $57\text{ dB}$ và $62\text{ dB}$. Tìm giá trị lớn nhất của góc $\widehat{xAy}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/figures/fig-08-l1.svg' | relative_url }}" alt="Hình vẽ giải bài L1/509">
  <figcaption>Hình vẽ lời giải Bài L1/509</figcaption>
</figure>

**Lời giải.** Vì $L = 10\lg\dfrac{\mathcal{P}}{4\pi R^2 I_0}$, mức cường độ âm lớn nhất đạt tại chân đường vuông góc $H, K$ hạ từ $O$ xuống $Ax, Ay$. Ta có:
$$L_H - L_A = 10\lg\frac{OA^2}{OH^2} = 7 \Rightarrow \frac{OA}{OH} = 10^{0{,}35} \approx 2{,}2387 \Rightarrow \sin A_1 = \frac{OH}{OA} \approx \frac{1}{2{,}2387} \Rightarrow A_1 \approx 26^\circ 31',$$
$$L_K - L_A = 10\lg\frac{OA^2}{OK^2} = 12 \Rightarrow \frac{OA}{OK} = 10^{0{,}6} \approx 3{,}981 \Rightarrow \sin A_2 = \frac{OK}{OA} \approx \frac{1}{3{,}981} \Rightarrow A_2 \approx 14^\circ 32'.$$
Vậy $\max \widehat{xAy} = A_1 + A_2 \approx 41^\circ$.

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng bạn Hoàng Bảo Minh Châu (THPT chuyên Quốc học Huế) có lời giải đúng.

## Bài L2/509

**Đề bài.** Máy phát điện xoay chiều một pha có công suất $P$ và điện áp hiệu dụng $U$ không đổi, hệ số công suất bằng 1, hiệu suất truyền tải ban đầu là $H$. Khi nối đúng máy biến áp lí tưởng để tăng áp, hiệu suất đạt $97{,}5\%$; khi nối nhầm cuộn sơ cấp và thứ cấp, hiệu suất chỉ còn $60\%$. Tìm $H$ và tỉ số vòng dây $k$ của cuộn sơ cấp và thứ cấp.

**Lời giải.** Công suất hao phí $\mathcal{P}_{hp} = \dfrac{\mathcal{P}^2}{U^2}R$ và hiệu suất $H = \dfrac{\mathcal{P} - \mathcal{P}_{hp}}{\mathcal{P}}$, nên $1 - H \propto \dfrac{1}{U^2}$.
- Khi nối đúng (điện áp phát $\dfrac{1}{k}U$): $1 - 0{,}975 \propto \dfrac{k^2}{U^2}$.
- Khi nối nhầm (điện áp phát $kU$): $1 - 0{,}6 \propto \dfrac{1}{k^2 U^2}$.

Lấy tỉ số hai hệ thức thu được $k^4 = \dfrac{0{,}025}{0{,}4} = \dfrac{1}{16} \Rightarrow k = 0{,}5$.
Lại có $\dfrac{1 - H}{1 - 0{,}6} = k^2 = 0{,}25 \Rightarrow 1 - H = 0{,}1 \Rightarrow H = 90\%$.

*Nhận xét (Nguyễn Xuân Quang):* Các bạn ở Hải Phòng, Hà Nội, Thừa Thiên Huế có lời giải đúng.
