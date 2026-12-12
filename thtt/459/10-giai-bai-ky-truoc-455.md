---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 455)"
slug: "10-giai-bai-ky-truoc-455"
section: "Giải bài kì trước"
author: "THTT"
issue: 459
month: "09"
year: 2015
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/459/10-giai-bai-ky-truoc-455/
---

## Bài T1/455

*Đề bài:* Tìm số tự nhiên có hơn $3$ chữ số sao cho khi xóa $3$ chữ số cuối cùng, lập phương của số mới bằng chính số ban đầu.

**Lời giải.** Gọi số cần tìm là $A = 1000N + P$ với $N \in \mathbb{N}^*$, $0 \le P < 1000$. Theo đề bài, $N^3 = 1000N + P \Leftrightarrow N(N^2 - 1000) = P$.

Vì $P \ge 0$ nên $N^2 \ge 1000 \Rightarrow N \ge 32$. Mặt khác $P < 1000$ suy ra $32(N^2 - 1000) \le N(N^2 - 1000) < 1000 \Rightarrow N^2 - 1000 < 32 \Rightarrow N^2 < 1032 \Rightarrow N < 33$.

Do đó $N = 32$. Thử lại $32^3 = 32768$ thỏa mãn. Vậy số cần tìm là $A = 32768$. $\blacksquare$

*Nhận xét:* Tuyên dương các bạn có lời giải đúng ở Vĩnh Phúc, Hà Nội. *(Việt Hải)*

## Bài T2/455

*Đề bài:* Cho $a, b > 0$ thỏa mãn $a^{2015} - a - 1 = 0$ và $b^{4030} - b - 3a = 0$. So sánh $a$ và $b$.

**Lời giải.** Xét bài toán tổng quát: $a^n - a - 1 = 0$ và $b^{2n} - b - 3a = 0$ với $n \in \mathbb{N},\; n > 1$.

Ta có $a^n = a + 1 > 1 \Rightarrow a > 1$, nên $a^{2n} = (a + 1)^2 > 4a$. Từ đó

$$\left(\frac{b}{a}\right)^{2n} = \frac{b^{2n}}{a^{2n}} = \frac{b + 3a}{a^{2n}} < \frac{b + 3a}{4a}.$$

Giả sử $a \le b$, khi đó $\dfrac{b + 3a}{4a} \le \dfrac{b + 3b}{4a} = \dfrac{b}{a}$, suy ra $\left(\dfrac{b}{a}\right)^{2n} < \dfrac{b}{a}$, vô lí vì $\dfrac{b}{a} \ge 1$. Vậy $a > b$. $\blacksquare$

*Nhận xét:* Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An. *(Nguyễn Xuân Bình)*

## Bài T3/455

*Đề bài:* Giải phương trình $x + y + x\sqrt{1 - y^2} + y\sqrt{1 - x^2} = \dfrac{3\sqrt{3}}{2}$.

**Lời giải.** Điều kiện: $|x| \le 1,\; |y| \le 1$ $(*)$. Áp dụng BĐT $2uv \le u^2 + v^2$:

$$x = \frac{1}{\sqrt{3}} \cdot 2x \cdot \frac{\sqrt{3}}{2} \le \frac{1}{\sqrt{3}}\left(x^2 + \frac{3}{4}\right), \qquad y \le \frac{1}{\sqrt{3}}\left(y^2 + \frac{3}{4}\right),$$

$$x\sqrt{1 - y^2} = \frac{1}{2\sqrt{3}} \cdot 2x\sqrt{3 - 3y^2} \le \frac{1}{2\sqrt{3}}(x^2 + 3 - 3y^2),$$

$$y\sqrt{1 - x^2} = \frac{1}{2\sqrt{3}} \cdot 2y\sqrt{3 - 3x^2} \le \frac{1}{2\sqrt{3}}(y^2 + 3 - 3x^2).$$

Cộng từng vế bốn bất đẳng thức trên ta được

$$x + y + x\sqrt{1 - y^2} + y\sqrt{1 - x^2} \le \frac{3\sqrt{3}}{2}.$$

Dấu bằng xảy ra khi và chỉ khi $x = y = \dfrac{\sqrt{3}}{2}$ và $x = \sqrt{3 - 3y^2},\; y = \sqrt{3 - 3x^2}$, tức $x = y = \dfrac{\sqrt{3}}{2}$ (thỏa mãn $(*)$). Vậy phương trình có nghiệm duy nhất $x = y = \dfrac{\sqrt{3}}{2}$. $\blacksquare$

*Nhận xét:* Tuyên dương các bạn có lời giải tốt ở Kon Tum, Hà Nội, Phú Thọ, Vĩnh Phúc. *(Nguyễn Anh Quân)*

## Bài T4/455

*Đề bài:* Cho đường tròn $(I)$ với hai điểm cố định $B, C$ và điểm $A$ di động sao cho $\triangle ABC$ nhọn. Lấy $M \in AC$ sao cho $MA = 3MC$, kẻ $MH \perp AB$ ($H \in AB$). Chứng minh $H$ thuộc một đường tròn cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/459/figures/fig-10-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/455">
  <figcaption>Hình vẽ Bài T4/455</figcaption>
</figure>

**Lời giải.** Vẽ đường kính $BD$ của $(I)$, suy ra $D$ cố định. Ta có $AD \perp AB$ và $MH \perp AB$ nên $AD \parallel MH$.

Gọi $N = MH \cap DC$. Theo định lí Thales, $\dfrac{CN}{ND} = \dfrac{CM}{MA} = \dfrac{1}{3}$, nên $N$ là điểm cố định. Mặt khác $\widehat{BCD} = 90^\circ$ nên tứ giác $BHNC$ nội tiếp vì $\widehat{BHN} = \widehat{BCN} = 90^\circ$. Do đó $H$ luôn thuộc đường tròn ngoại tiếp tam giác $BCN$ cố định. $\blacksquare$

*Nhận xét:* Tổng quát, khi $M$ chia $AC$ theo tỉ số $k$ cho trước thì $H$ vẫn thuộc đường tròn cố định. Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Hải Dương, Cần Thơ, Thanh Hóa. *(Nguyễn Thanh Hồng)*

## Bài T5/455

*Đề bài:* Tìm các số nguyên tố $x, y$ thỏa mãn $(x^2 + 2)^2 = 2y^4 + 11y^2 + x^2y^2 + 9$.

**Lời giải.**

*Cách 1.* Phương trình tương đương với

$$(x^2 + 2)^2 - (y^2 + 3)^2 = y^2(x^2 + y^2 + 5) \Leftrightarrow (x^2 - y^2 - 1)(x^2 + y^2 + 5) = y^2(x^2 + y^2 + 5).$$

Chia hai vế cho $x^2 + y^2 + 5 > 0$ thu được $x^2 - 1 = 2y^2 \Leftrightarrow (x - 1)(x + 1) = 2y^2$.

Suy ra $x$ lẻ, nên $(x - 1)(x + 1) \;\vdots\; 4 \Rightarrow 2y^2 \;\vdots\; 4 \Rightarrow y \;\vdots\; 2$. Vì $y$ nguyên tố nên $y = 2$, từ đó $x^2 = 9 \Rightarrow x = 3$.

*Cách 2.* Xét số dư khi chia cho $4$: nếu $y$ lẻ thì $y^2 \equiv y^4 \equiv 1 \pmod 4$, vế phải đồng dư $2$ hoặc $3 \pmod 4$, trong khi vế trái $(x^2 + 2)^2 \equiv 0$ hoặc $1 \pmod 4$, vô lí. Vậy $y = 2$, suy ra $x = 3$. $\blacksquare$

*Nhận xét:* Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Quảng Ngãi, Kon Tum. *(Phạm Thị Bạch Ngọc)*

## Bài T6/455

*Đề bài:* Giải hệ phương trình

$$\begin{cases} x^3 + y^3 = 4y^2 - 5y + 3x + 4 \\ 2y^3 + z^3 = 4z^2 - 5z + 6y + 6 \\ 3z^3 + x^3 = 4x^2 - 5x + 9z + 8. \end{cases}$$

**Lời giải.** Hệ phương trình tương đương với

$$\begin{cases} (x - 2)(x + 1)^2 = (2 - y)(y - 1)^2 & (1) \\ 2(y - 2)(y + 1)^2 = (2 - z)(z - 1)^2 & (2) \\ 3(z - 2)(z + 1)^2 = (2 - x)(x - 1)^2. & (3) \end{cases}$$

- Nếu $x = 2$, từ (1) có $y \in \{1, 2\}$, từ (3) có $z \in \{-1, 2\}$; thay vào (2) chỉ nhận $y = z = 2$. Tương tự nếu $y = 2$ hoặc $z = 2$ đều dẫn tới $x = y = z = 2$.
- Nếu $x, y, z \ne 2$, nhân từng vế (1), (2), (3) và rút gọn $(x - 2)(y - 2)(z - 2) \ne 0$:

$$(x - 1)^2(y - 1)^2(z - 1)^2 + 6(x + 1)^2(y + 1)^2(z + 1)^2 = 0.$$

Suy ra trong ba số $x, y, z$ có một số bằng $1$ và một số bằng $-1$; kiểm tra trực tiếp vào (1)–(3) thấy vô nghiệm.

Vậy hệ có nghiệm duy nhất $(x; y; z) = (2; 2; 2)$. $\blacksquare$

*Nhận xét:* Tuyên dương các bạn có lời giải chặt chẽ ở Nam Định, Hà Nội, Hải Dương, Yên Bái, Hà Tĩnh, Bình Thuận, Cà Mau, Bình Phước, Vĩnh Long. *(Trần Hữu Nam)*


## Bài T7/455

*Bài toán:* Cho $\triangle ABC$ có độ dài các cạnh $a, b, c$ và ba đường trung tuyến tương ứng $m_a, m_b, m_c$. Chứng minh bất đẳng thức $(a^2 + b^2 + c^2)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 2\sqrt{3}(m_a + m_b + m_c)$.

**Lời giải.** Sử dụng công thức trung tuyến $4m_a^2 = 2(b^2 + c^2) - a^2$ kết hợp bất đẳng thức AM-GM cho hai số dương $4m_a^2$ và $3a^2$:

$$2(a^2 + b^2 + c^2) = 4m_a^2 + 3a^2 \ge 4\sqrt{3}\,a m_a \implies \frac{a^2 + b^2 + c^2}{a} \ge 2\sqrt{3}\,m_a.$$

Viết hai đánh giá tương tự cho $b, c$ rồi cộng lại, ta thu được bất đẳng thức cần chứng minh. Dấu bằng xảy ra khi và chỉ khi $4m_a^2 = 3a^2,\; 4m_b^2 = 3b^2,\; 4m_c^2 = 3c^2 \iff a = b = c$, nghĩa là $\triangle ABC$ đều. $\blacksquare$

*Người phụ trách:* Hồ Quang Vinh.

## Bài T8/455

*Bài toán:* Trong tam giác nhọn $ABC$, tìm giá trị lớn nhất của biểu thức

$$M = \frac{\tan^2 A + \tan^2 B}{\tan^4 A + \tan^4 B} + \frac{\tan^2 B + \tan^2 C}{\tan^4 B + \tan^4 C} + \frac{\tan^2 C + \tan^2 A}{\tan^4 C + \tan^4 A}.$$

**Lời giải.** Với mọi $u, v > 0$, ta luôn có $(u - v)^2(u^2 + uv + v^2) \ge 0 \iff u^4 + v^4 \ge uv(u^2 + v^2)$, suy ra $\dfrac{u^2 + v^2}{u^4 + v^4} \le \dfrac{1}{uv}$.

Áp dụng đánh giá này cho từng phân thức của $M$:

$$M \le \frac{1}{\tan A\tan B} + \frac{1}{\tan B\tan C} + \frac{1}{\tan C\tan A} = \frac{\tan A + \tan B + \tan C}{\tan A\tan B\tan C} = 1.$$

Đẳng thức đạt được khi $A = B = C = 60^\circ$. Vậy $\max M = 1$. *(Mở rộng: kết quả vẫn đúng khi thay cặp số mũ $(2, 4)$ bởi $(n, n+2)$ với mọi $n \in \mathbb{N}^*$; phụ trách: Nguyễn Anh Dũng.)* $\blacksquare$

## Bài T9/455

*Bài toán:* Xác định hệ số của $x^2$ khi khai triển tích $(1 + x)(1 + 2x)(1 + 4x)\cdots(1 + 2^{2013}x)$.

**Lời giải.** Hệ số cần tìm bằng tổng tất cả các tích đôi $2^i \cdot 2^j$ với $0 \le i < j \le 2013$:

$$S = \sum_{i=0}^{2012} 2^i \sum_{j=i+1}^{2013} 2^j = \sum_{i=0}^{2012} 2^i(2^{2014} - 2^{i+1}) = (2^{2013} - 1)2^{2014} - 2 \cdot \frac{4^{2013} - 1}{3}$$

$$= 2^{4027} - 2^{2014} - \frac{2^{4027} - 2}{3} = \frac{1}{3}(2^{4028} + 2) - 2^{2014}. \quad \blacksquare$$

*Người phụ trách:* Nguyễn Minh Đức.

## Bài T10/455

*Bài toán:* Cho $n$ số dương $a_1, \dots, a_n$ thỏa mãn $\sum_{k=1}^n a_k = \sum_{k=1}^n \dfrac{1}{a_k}$. Tìm GTNN của $A = a_1 + \dfrac{a_2^2}{2} + \dots + \dfrac{a_n^n}{n}$.

**Lời giải.** Theo AM-GM: $\left(\sum_{k=1}^n a_k\right)^2 = \left(\sum_{k=1}^n a_k\right)\left(\sum_{k=1}^n \dfrac{1}{a_k}\right) \ge n^2$, suy ra $\sum_{k=1}^n a_k \ge n$.

Áp dụng AM-GM cho từng số hạng $\dfrac{a_k^k + (k - 1)}{k} \ge a_k$ ($k = 1, \dots, n$):

$$A = \sum_{k=1}^n \frac{a_k^k + k - 1}{k} - \sum_{k=2}^n \left(1 - \frac{1}{k}\right) \ge \sum_{k=1}^n a_k - (n - 1) + \sum_{k=2}^n \frac{1}{k} \ge 1 + \frac{1}{2} + \dots + \frac{1}{n}.$$

Dấu bằng xảy ra tại $a_1 = \dots = a_n = 1$. Vậy $\min A = \sum_{k=1}^n \dfrac{1}{k}$. *(Phụ trách: Nguyễn Văn Mậu.)* $\blacksquare$

## Bài T11/455

*Bài toán:* Tìm hằng số thực $k$ lớn nhất sao cho bất cứ khi nào $|a| + |b| + |c| < k$ thì hệ bất phương trình $\begin{cases} x^{16} + ax^9 + bx^4 + cx + 15 \le 0 & (1) \\ |x^{16} - x^9 + 1| + |x^4 - x + 1| \le 2 & (2) \end{cases}$ vô nghiệm.

**Lời giải** *(theo Trần Bá Khôi, THPT chuyên ĐHSP Hà Nội)*.

Khi $x < 0$ hoặc $x > 1$ thì $x^{16} - x^9 > 0$ và $x^4 - x > 0$, nên vế trái (2) lớn hơn $2$. Ngược lại, khi $0 \le x \le 1$, hai biểu thức trong trị tuyệt đối đều không âm và tổng bằng $2 + x^9(x^7 - 1) + x(x^3 - 1) \le 2$. Do đó tập nghiệm của (2) là $[0; 1]$.

Nếu hệ có nghiệm $x_0 \in [0; 1]$ thì rõ ràng $x_0 > 0$, và theo AM-GM:

$$16x_0 \le x_0^{16} + 15 \le -(ax_0^9 + bx_0^4 + cx_0) \le (|a| + |b| + |c|)x_0 \implies |a| + |b| + |c| \ge 16.$$

Vậy với mọi $k \le 16$, hệ luôn vô nghiệm. Với $k > 16$, chọn $(a, b, c) = (0, 0, -16)$ ta có $|a| + |b| + |c| = 16 < k$ và hệ nhận $x_0 = 1$ làm nghiệm. Suy ra $k_{\max} = 16$. *(Phụ trách: Đặng Hùng Thắng.)* $\blacksquare$

## Bài T12/455

*Bài toán:* Cho tam giác nhọn $ABC$ nội tiếp $(O)$, đường cao $AD$. Hai tiếp tuyến tại $B, C$ của $(O)$ cắt nhau ở $T$; $(T)$ là đường tròn tâm $T$ đi qua $B, C$. Lấy $K \in AD$ sao cho $\widehat{BKC} = 90^\circ$. Trọng tâm $G$ của $\triangle ABC$ thỏa $KG \cap OT = L$. Trên $BC$ lấy $P, Q$ sao cho $LP \parallel OB,\; LQ \parallel OC$; trên $CA, AB$ lấy $E, F$ sao cho $QE \perp BC,\; PF \perp BC$. Chứng minh $(AEF)$ tiếp xúc với $(T)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/459/figures/fig-10-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/455">
  <figcaption>Hình vẽ Bài T12/455</figcaption>
</figure>

**Lời giải** *(theo Nguyễn Văn Thế, THPT chuyên Hà Tĩnh)*.

Gọi $H$ là trực tâm $\triangle ABC$; $M, I$ là trung điểm $BC, EF$; $N = BH \cap AC,\; Y = TO \cap AC$; $X$ là giao điểm thứ hai của $(BMF)$ và $(CME)$.

Ta có $G = OH \cap MA$; $M, I \in OT$ và $\triangle AHN \sim \triangle YCM$. Do các quan hệ song song $OM \parallel HA,\; LQ \parallel OC,\; QE \parallel MY$:

$$\frac{KA}{KH} = \frac{LM}{LO} = \frac{QM}{QC} = \frac{EY}{EC} \implies \triangle KHN \sim \triangle ECM.$$

Vì $BKNC$ nội tiếp nên $\widehat{KCB} = \widehat{KNH} = \widehat{EMC}$, tương tự $\widehat{KBC} = \widehat{FMB}$. Suy ra $\widehat{FME} = 180^\circ - \widehat{KBC} - \widehat{KCB} = \widehat{BKC} = 90^\circ$.

Từ đó $\widehat{FXE} = (180^\circ - \widehat{FXM}) + (180^\circ - \widehat{EXM}) = \widehat{FBM} + \widehat{ECM} = 180^\circ - \widehat{FAE}$, nên $AFXE$ nội tiếp (1). Đồng thời $\widehat{BXC} = \widehat{FME} + \widehat{BAC} = 90^\circ + \widehat{BAC} = 180^\circ - \dfrac{\widehat{BTC}}{2}$, nên $X \in (T)$ (2).

Cuối cùng, do $BFXM$ nội tiếp, $EQ \parallel IM$ và $IM = IE = IF$, ta tính được

$$\widehat{FXB} = \widehat{FMB} = \widehat{MEQ} = \widehat{EMI} = \widehat{IEM} = \widehat{IEX} + \widehat{MEX} = \widehat{FEX} + \widehat{BCX}. \tag{3}$$

Từ (1), (2), (3) suy ra hai đường tròn $(AEF)$ và $(T)$ tiếp xúc nhau tại $X$. *(Phụ trách: Nguyễn Minh Hà.)* $\blacksquare$


## Bài L1/455

*Bài toán:* Cho mạch điện xoay chiều $RLC$ nối tiếp có điện áp hai đầu $u_{AB} = 100\sqrt{5}\cos(100\pi t)\text{ (V)}$, dung kháng $Z_C = 3R$, vôn kế lí tưởng $V$ mắc hai đầu đoạn $RC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/459/figures/fig-10-l1.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/455">
  <figcaption>Hình vẽ Bài L1/455</figcaption>
</figure>

1. Khi $L = L_1$: số chỉ vôn kế là $U_1$, dòng điện sớm pha $\varphi_1$. Khi $L = L_2 = 2L_1$: số chỉ vôn kế là $U_2 = U_1/2$, dòng điện trễ pha $\varphi_2$. Tính $\varphi_1, \varphi_2$ và viết $u_V(t)$ khi $L = L_2$.
2. Cho $R = 20\;\Omega$. Tìm $L_3$ để $U_V$ đạt giá trị lớn nhất và viết $u_V(t)$.
3. Giữ $R = 20\;\Omega$. Tìm $L_4$ để $U_L$ đạt giá trị lớn nhất và viết $u_L(t)$.

**Hướng dẫn giải.**

- Phần (1): Vì $U_V = I Z_{RC}$ với $Z_{RC} = R\sqrt{10}$ không đổi nên $I_2 = I_1/2$, tức $4[R^2 + (Z_{L_1} - 3R)^2] = R^2 + (2Z_{L_1} - 3R)^2$. Giải ra $Z_{L_1} = \dfrac{5}{2}R$. Từ đó $\tan\varphi_1 = -\dfrac{1}{2} \Rightarrow \varphi_1 \approx -0{,}46\text{ rad}$ và $\tan\varphi_2 = 2 \Rightarrow \varphi_2 \approx 1{,}11\text{ rad}$. Với $L = L_2$, $U_V = 100\sqrt{5}\text{ V}$, độ lệch pha $\varphi_{u_V/i} = \arctan(-3) \approx -1{,}25\text{ rad}$ nên $u_V(t) = 100\sqrt{10}\cos(100\pi t - 2{,}36)\text{ (V)}$.
- Phần (2): $U_V$ lớn nhất khi cộng hưởng $Z_{L_3} = Z_C = 60\;\Omega \Rightarrow L_3 = \dfrac{60}{100\pi} \approx 0{,}19\text{ H}$, $U_{V\max} = 500\text{ V}$, và $u_V(t) = 500\sqrt{2}\cos(100\pi t - 1{,}25)\text{ (V)}$.
- Phần (3): Đặt $x = 1/Z_{L_4}$, cực tiểu của $10R^2x^2 - 6Rx + 1$ đạt tại $x = \dfrac{3}{10R}$, cho $Z_{L_4} = \dfrac{200}{3}\;\Omega \Rightarrow L_4 = \dfrac{2}{3\pi} \approx 0{,}21\text{ H}$, $U_{L\max} = 500\text{ V}$, $\tan\varphi = \dfrac{1}{3} \Rightarrow \varphi \approx 0{,}32\text{ rad}$, thu được $u_L(t) = 500\sqrt{2}\cos(100\pi t + 1{,}25)\text{ (V)}$. *(Đinh Thị Thái Quỳnh)* $\blacksquare$

## Bài L2/455

*Bài toán:* Một vật chuyển động theo cung tròn thẳng đứng bán kính $R$ từ trạng thái bay ngang $v_0 = 320\text{ km/h}$ với quy luật $v^2 = v_0^2 - 2gy$, vận tốc ở đỉnh cao nhất $v_1 = 160\text{ km/h}$. Tính gia tốc tại đỉnh cao nhất và tại điểm vận tốc thẳng đứng hướng lên.

**Hướng dẫn giải.**

Tại đỉnh cao nhất ($y = 2R$): $v_1^2 = v_0^2 - 4gR$ với $v_1 = v_0/2$ cho $R = \dfrac{3v_0^2}{16g}$. Đạo hàm theo thời gian hệ thức $v^2 = v_0^2 - 2gy$ thu được $2va_t = -2gv_y \Rightarrow a_t = -g\dfrac{v_y}{v}$.

- Ở đỉnh cao nhất: $v_y = 0 \Rightarrow a_t = 0$, $a_n = \dfrac{v_1^2}{R} = \dfrac{4}{3}g$, suy ra $a = \dfrac{4}{3}g$.
- Ở điểm vận tốc hướng thẳng đứng lên ($y = R$): $v_2^2 = v_0^2 - 2gR = \dfrac{5}{8}v_0^2$, $v_y = v_2 \Rightarrow a_t = -g$, $a_n = \dfrac{v_2^2}{R} = \dfrac{10}{3}g$, suy ra $a = \sqrt{a_t^2 + a_n^2} = \dfrac{\sqrt{109}}{3}g$. *(Nguyễn Xuân Quang)* $\blacksquare$
