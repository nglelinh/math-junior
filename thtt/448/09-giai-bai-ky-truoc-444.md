---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 444)"
slug: "09-giai-bai-ky-truoc-444"
section: "Giải bài kì trước"
author: "Ban Biên tập TH&TT"
issue: 448
month: "10"
year: 2014
magazine_pages: "18–25"
pages: "18–25"
lang: vi
permalink: /thtt/448/09-giai-bai-ky-truoc-444/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/444 (Lớp 6)

*Tìm số nguyên dương $n$ lớn nhất sao cho số $2013$ viết được dưới dạng $a_1 + a_2 + \dots + a_n$, trong đó $a_1, a_2, \dots, a_n$ đều là hợp số. Kết quả bài toán trên có thay đổi không, nếu thay số $2013$ bằng số $2014$?*

**Lời giải.** Ta giải bài toán tổng quát đối với số $a = a_1 + a_2 + \dots + a_n$, trong đó $a_1, a_2, \dots, a_n$ đều là hợp số. Để số các số hạng $n$ là lớn nhất thì các số hạng phải nhỏ nhất. Chú ý rằng hợp số chẵn nhỏ nhất bằng $4$ và hợp số lẻ nhỏ nhất bằng $9$. Vì thế ta viết số $a$ trong dạng $a = 4k + r$ với $0 \le r \le 3$. Xảy ra bốn trường hợp sau:
- Nếu $a = 4k$ thì số $n$ lớn nhất bằng $k$;
- Nếu $a = 4k + 1$ thì viết $a = 4(k - 2) + 9$ nên số $n$ lớn nhất bằng $k - 1$;
- Nếu $a = 4k + 2$ thì viết $a = 4(k - 1) + 6$ nên số $n$ lớn nhất bằng $k$;
- Nếu $a = 4k + 3$ thì viết $a = 4(k - 3) + 6 + 9$ nên số $n$ lớn nhất bằng $k - 1$.

Áp dụng với $a = 2013 = 4 \cdot 503 + 1 = 4 \cdot 501 + 9$ thì số $n$ lớn nhất bằng $502$; với $a = 2014 = 4 \cdot 503 + 2 = 4 \cdot 502 + 6$ thì số $n$ lớn nhất bằng $503$. $\square$

*Nhận xét (Việt Hải):* Tuyên dương các bạn có lời giải đúng ở Nghệ An và Quảng Ngãi.

## Bài T2/444 (Lớp 7)

*Cho tam giác $ABC$ vuông tại $A$, $\widehat{B} = 60^\circ$. Trên cạnh $AC$ lấy điểm $E$ sao cho $\widehat{ABE} = 20^\circ$. Trên tia $BE$ lấy điểm $K$ sao cho $EK = BC$. Tính số đo $\widehat{BCK}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/t2-444.svg' | relative_url }}" alt="Hình vẽ Bài T2/444">
  <figcaption>Hình vẽ Bài T2/444</figcaption>
</figure>

Lấy điểm $F$ trên $BK$ sao cho $BF = BC$. Kẻ tia phân giác của góc $EBC$, cắt $FC$ tại $H$. Tam giác $FBC$ cân, có $BH$ là phân giác nên cũng là đường cao, tức $BH \perp FC$, suy ra $\widehat{CFE} = \widehat{CEF} = 70^\circ \Rightarrow \widehat{CEB} = \widehat{CFK} = 110^\circ$ và $CE = CF$.

Xét hai tam giác $CEB$ và $CFK$ có $BE = FK$ (do $BF = EK = BC$), $\widehat{CEB} = \widehat{CFK}$, $CE = CF$ (theo trên), do đó $\triangle CEB = \triangle CFK$ (c.g.c) $\Rightarrow CB = CK$. Tam giác $CBK$ cân tại $C$ nên $\widehat{BKC} = \widehat{KBC} = 40^\circ$. Vậy $\widehat{BCK} = 100^\circ$. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Bài toán tương đối dễ, tất cả các bạn tham gia gửi bài đều cho kết quả đúng. Ta có thể thay giả thiết $\widehat{B} = 60^\circ, \widehat{ABE} = 20^\circ$ bằng $\widehat{ABE} = \dfrac{1}{3}\widehat{ABC}$, vẫn có kết quả $\triangle BCK$ cân tại $C$. Tuyên dương nhiều bạn ở Phú Thọ, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Bình Định.

## Bài T3/444

*Giải bất phương trình:*

$$\frac{x^2 + 8}{x + 1} + \frac{x^3 + 8}{x^2 + 1} + \frac{x^4 + 8}{x^3 + 1} + \dots + \frac{x^{101} + 8}{x^{100} + 1} \ge 800.$$

**Lời giải.** ĐK: $x \ne -1$. BPT tương đương với

$$\left(\frac{x^2 + 8}{x + 1} - 8\right) + \left(\frac{x^3 + 8}{x^2 + 1} - 8\right) + \dots + \left(\frac{x^{101} + 8}{x^{100} + 1} - 8\right) \ge 0$$

$$\Leftrightarrow \frac{x^2 - 8x}{x + 1} + \frac{x^3 - 8x^2}{x^2 + 1} + \dots + \frac{x^{101} - 8x^{100}}{x^{100} + 1} \ge 0 \Leftrightarrow x(x - 8)\left(\frac{1}{x + 1} + \frac{x}{x^2 + 1} + \dots + \frac{x^{99}}{x^{100} + 1}\right) \ge 0$$

$$\Leftrightarrow x(x - 8) \cdot P \ge 0 \tag{1}$$

với $P = \dfrac{1}{x + 1} + \dfrac{x}{x^2 + 1} + \dots + \dfrac{x^{99}}{x^{100} + 1}$.
- Với $x \ge 8$ thì $x(x - 8) \ge 0, P > 0$ nên $\text{VT}(1) \ge 0$. Suy ra $x \ge 8$ là nghiệm của $(1)$.
- Với $0 < x < 8$ thì $x(x - 8) < 0, P > 0$ nên $\text{VT}(1) < 0$. Suy ra $0 < x < 8$ không là nghiệm của $(1)$.
- Với $-1 < x \le 0$ thì $x(x - 8) \ge 0$. Ta có:

$$P = \left(\frac{1}{x + 1} + \frac{x}{x^2 + 1}\right) + \left(\frac{x^2}{x^3 + 1} + \frac{x^3}{x^4 + 1}\right) + \dots + \left(\frac{x^{98}}{x^{99} + 1} + \frac{x^{99}}{x^{100} + 1}\right).$$

Với mọi $k \in \mathbb{N}^*$ và $-1 < x \le 0$ ta có $\dfrac{1}{x + 1} + \dfrac{x}{x^2 + 1} = \dfrac{2x^2 + x + 1}{(x + 1)(x^2 + 1)} > 0$ và $\dfrac{x^{2k}}{x^{2k+1} + 1} + \dfrac{x^{2k+1}}{x^{2k+2} + 1} = \dfrac{x^{2k}(2x^{2k+2} + x + 1)}{(x^{2k+1} + 1)(x^{2k+2} + 1)} \ge 0$. Do đó $P > 0$. Suy ra $\text{VT}(1) \ge 0$. Vậy $-1 < x \le 0$ là nghiệm của $(1)$.
- Với $x < -1$ thì $x(x - 8) > 0, P < 0$ nên $\text{VT}(1) < 0$. Suy ra $x < -1$ không là nghiệm của $(1)$.

Vậy tập nghiệm của BPT đã cho là $S = (-1; 0] \cup [8; +\infty)$. $\square$

*Nhận xét (Trần Hữu Nam):* Một số bạn không xét đủ các trường hợp nên để sót nghiệm. Tuyên dương các bạn có lời giải tốt ở Hà Nội, Hà Nam, Quảng Ngãi.

## Bài T4/444

*Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ có $\widehat{BAD}$ tù. Qua $A$ vẽ các tia vuông góc với $AD, AB$ lần lượt cắt các cạnh $CB, CD$ tại $P$ và $Q$. Giả sử đường thẳng $PQ$ cắt đường thẳng $BD$ tại $M$. Chứng minh rằng $\widehat{MAC} = 90^\circ$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/t4-444.svg' | relative_url }}" alt="Hình vẽ Bài T4/444">
  <figcaption>Hình vẽ Bài T4/444</figcaption>
</figure>

Tứ giác $ABCD$ nội tiếp nên $\widehat{DAB} + \widehat{BCD} = 180^\circ$ $(1)$. Ta có $\widehat{DAB} + \widehat{QAP} = \widehat{DAP} + \widehat{QAB} = 90^\circ + 90^\circ = 180^\circ$ $(2)$. Từ $(1)$ và $(2)$ suy ra $\widehat{BCD} = \widehat{QAP}$.

Lấy điểm $E$ đối xứng với $A$ qua $PQ$ thì $\widehat{QAP} = \widehat{QEP}$. Do đó $\widehat{QEP} = \widehat{BCD}$, mà $E$ và $C$ cùng thuộc nửa mặt phẳng bờ $PQ$ nên tứ giác $PQEC$ nội tiếp. Suy ra $\widehat{ECQ} = \widehat{EPQ}$ (hai góc nội tiếp cùng chắn $\widehat{EQ}$).

Ta có $\widehat{EPQ} = \widehat{APQ}$ (tính chất đối xứng); $\widehat{APQ} = \widehat{DAE}$ (cùng phụ với $\widehat{EAP}$) nên $\widehat{EPQ} = \widehat{DAE}$. Do đó tứ giác $DACE$ nội tiếp, hay $E$ thuộc đường tròn $(O)$. Khi đó $\widehat{DBE} = \widehat{DAE} = \widehat{QPE}$, suy ra tứ giác $MEPB$ nội tiếp.

Do đó $\widehat{MEP} + \widehat{MBP} = 180^\circ$. Lại có $\widehat{MEP} = \widehat{MAP}$; $\widehat{MBP} = \widehat{DAC}$ suy ra $\widehat{MAP} + \widehat{DAC} = 180^\circ \Rightarrow \widehat{MAC} + \widehat{CAP} + \widehat{DAC} = 180^\circ \Rightarrow \widehat{MAC} + \widehat{DAP} = 180^\circ$. Mà $\widehat{DAP} = 90^\circ$ nên $\widehat{MAC} = 90^\circ$ (đpcm). $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Bài này có ít bạn gửi lời giải đến tòa soạn. Tuyên dương bạn Nguyễn Hồng Quốc Khánh (9C, THCS Đặng Thai Mai, TP. Vinh, Nghệ An) có lời giải tốt.

## Bài T5/444

*Giải hệ phương trình:*

$$\begin{cases} \sqrt{2x - 3} - \sqrt{y} = 2x - 6 & (1) \\ x^3 + y^3 + 7(x + y)xy = 8xy\sqrt{2(x^2 + y^2)}. & (2) \end{cases}$$

**Lời giải.** Điều kiện: $x \ge \dfrac{3}{2}, y \ge 0$ $(*)$.

Áp dụng bất đẳng thức Cauchy cho $2$ số ta có:

$$\begin{aligned} x^3 + y^3 + 7(x + y)xy &= (x + y)^3 + 4(x + y)xy \ge 2\sqrt{(x + y)^3 \cdot 4(x + y)xy} = 4(x + y)^2\sqrt{xy} \\ &= 4\sqrt{xy}\left[(x^2 + y^2) + 2xy\right] \ge 4\sqrt{xy} \cdot 2\sqrt{(x^2 + y^2) \cdot 2xy} = 8xy\sqrt{2(x^2 + y^2)}. \end{aligned}$$

Như vậy, $x^3 + y^3 + 7(x + y)xy \ge 8xy\sqrt{2(x^2 + y^2)}$ và đẳng thức xảy ra $\Leftrightarrow x = y$. Do đó PT(2) $\Leftrightarrow x = y$.

Thay $x = y$ vào PT(1) thì PT(1) trở thành $\sqrt{2x - 3} - \sqrt{x} = 2x - 6$

$$\Leftrightarrow (\sqrt{2x - 3} - \sqrt{x})(\sqrt{2x - 3} + \sqrt{x}) = 2(x - 3)(\sqrt{2x - 3} + \sqrt{x})$$

$$\Leftrightarrow (x - 3)(2\sqrt{2x - 3} + 2\sqrt{x} - 1) = 0 \Leftrightarrow x = 3$$

(do $x \ge \dfrac{3}{2} \Rightarrow 2\sqrt{2x - 3} + 2\sqrt{x} - 1 > 0$). Vậy HPT đã cho có nghiệm duy nhất $x = y = 3$. $\square$

*Nhận xét (Nguyễn Anh Quân):* Đa số các bạn đều giải đúng bằng nhiều cách biến đổi khác nhau (đặt $y = kx$, trục căn thức, hoặc đặt $S = x + y, P = xy$). Tuyên dương nhiều bạn ở Nghệ An, Bình Định, Vĩnh Long, Phú Yên, Quảng Nam, Quảng Ngãi, Phú Thọ, Thái Bình, Thanh Hóa, Hà Nội, Vĩnh Phúc.

## Bài T6/444

*Cho $a, b, c$ là các số thực dương thỏa mãn $abc = 1$. Chứng minh rằng:*

$$a^3 + b^3 + c^3 + \frac{ab}{a^2 + b^2} + \frac{bc}{b^2 + c^2} + \frac{ca}{c^2 + a^2} \ge \frac{9}{2}.$$

**Lời giải.** BĐT phải chứng minh tương đương với

$$2(a^3 + b^3 + c^3) + \frac{2ab}{a^2 + b^2} + \frac{2bc}{b^2 + c^2} + \frac{2ca}{c^2 + a^2} \ge 9. \tag{1}$$

Với các số dương $a, b, c$, ta có: $a^3 + b^3 \ge ab^2 + a^2b$; $b^3 + c^3 \ge bc^2 + b^2c$; $c^3 + a^3 \ge ca^2 + c^2a$. Cộng theo vế ba BĐT trên, suy ra $2(a^3 + b^3 + c^3) \ge c(a^2 + b^2) + a(b^2 + c^2) + b(c^2 + a^2)$, suy ra

$$2(a^3 + b^3 + c^3) \ge a^3 + b^3 + c^3 + \frac{c(a^2 + b^2) + a(b^2 + c^2) + b(c^2 + a^2)}{2}. \tag{2}$$

Ta chứng minh rằng

$$a^3 + b^3 + c^3 + \frac{c(a^2 + b^2) + a(b^2 + c^2) + b(c^2 + a^2)}{2} + \frac{2ab}{a^2 + b^2} + \frac{2bc}{b^2 + c^2} + \frac{2ca}{c^2 + a^2} \ge 9. \tag{3}$$

Áp dụng BĐT Cauchy (lưu ý $abc = 1$): $a^3 + b^3 + c^3 \ge 3\sqrt[3]{a^3 b^3 c^3} = 3$; $\dfrac{c(a^2 + b^2)}{2} + \dfrac{2ab}{a^2 + b^2} \ge 2\sqrt{\dfrac{c(a^2 + b^2)}{2} \cdot \dfrac{2ab}{a^2 + b^2}} = 2$. Tương tự $\dfrac{a(b^2 + c^2)}{2} + \dfrac{2bc}{b^2 + c^2} \ge 2$, $\dfrac{b(c^2 + a^2)}{2} + \dfrac{2ca}{c^2 + a^2} \ge 2$. Cộng theo vế bốn BĐT trên ta được $(3)$. Từ $(2)$ và $(3)$ suy ra $(1)$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Bài toán không khó nên có nhiều bạn gửi bài giải tốt ở Tiền Giang, Thanh Hóa, Vĩnh Long, Nghệ An, Hà Tĩnh, Bà Rịa – Vũng Tàu, Ninh Thuận, Quảng Trị, Đồng Nai.

## Bài T7/444

*Cho tam giác $ABC$, $D$ là trung điểm của cạnh $BC$, điểm $M$ tùy ý thuộc khoảng $BD$. Vẽ hình bình hành $MEAF$ với $E$ thuộc $AB$ và $F$ thuộc $AC$, $MF$ cắt $AD$ tại $H$. Đường thẳng qua $B$ song song với $EH$ cắt $MF$ tại $K$; $AK$ cắt $BC$ tại $I$. Tính $\dfrac{IB}{ID}$.*

**Lời giải** *(Theo bạn Nguyễn Tiến Đạt, 11T, THPT chuyên Lam Sơn, Thanh Hóa).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/t7-444.svg' | relative_url }}" alt="Hình vẽ Bài T7/444">
  <figcaption>Hình vẽ Bài T7/444</figcaption>
</figure>

Qua $D$ kẻ đường thẳng song song với $AB$, cắt tia $AI$ tại $P$. Áp dụng định lí Thales cho các đoạn song song ta có:
- $\dfrac{IB}{ID} = \dfrac{AB}{DP} = \dfrac{AB}{HK} \cdot \dfrac{HK}{DP}$ (vì $DP \parallel AB$). $(1)$
- $\dfrac{AB}{HK} = \dfrac{AB}{BE} = \dfrac{BC}{BM}$ (vì $ME \parallel AC$). $(2)$
- $\dfrac{HK}{DP} = \dfrac{AH}{AD} = \dfrac{BM}{BD}$ (vì $HK \parallel DP$ và $MH \parallel AB$). $(3)$

Từ $(1), (2), (3)$ suy ra $\dfrac{IB}{ID} = \dfrac{BC}{BM} \cdot \dfrac{BM}{BD} = \dfrac{BC}{BD} = 2$. Vậy $\dfrac{IB}{ID} = 2$. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Có thể gọi $Q$ là giao điểm của $PD$ và $AC$ để chứng minh $(BDIC) = -1 \Rightarrow \dfrac{IB}{ID} = 2$, hoặc dùng định lí Menelaus. Tuyên dương nhiều bạn ở Vĩnh Long, Quảng Nam, Hà Tĩnh, Cần Thơ, Hà Nội, TP. Hồ Chí Minh, Long An, Ninh Thuận, Nghệ An.

## Bài T8/444

*Cho dãy số $(v_n)_n$ thỏa mãn $\begin{cases} v_1 = 5 \\ v_{n+1} = v_n^4 - 4v_n^2 + 2. \end{cases}$ Xác định số hạng tổng quát $v_n$.*

**Lời giải** *(Theo đa số các bạn).* Sử dụng hằng đẳng thức sau:

$$8m^4 - 8m^2 + 1 = \frac{1}{2}\left(a^4 + \frac{1}{a^4}\right), \quad \text{với } m = \frac{1}{2}\left(a + \frac{1}{a}\right). \tag{1}$$

Đặt $\dfrac{v_n}{2} = u_n$, ta thu được

$$\begin{cases} u_1 = \dfrac{5}{2} = \dfrac{1}{2}\left(a + \dfrac{1}{a}\right), \; a = \dfrac{1}{2}(5 + \sqrt{21}) \\ u_{n+1} = 8u_n^4 - 8u_n^2 + 1. \end{cases} \tag{2}$$

Theo $(1)$ thì $u_2 = \dfrac{1}{2}\left(a^4 + \dfrac{1}{a^4}\right)$, $u_3 = \dfrac{1}{2}\left(a^{4^2} + \dfrac{1}{a^{4^2}}\right), \dots$ Bằng phương pháp quy nạp, ta thu được $u_n = \dfrac{1}{2}\left(a^{4^{n-1}} + \dfrac{1}{a^{4^{n-1}}}\right)$. Vậy

$$v_n = \left(\frac{5 + \sqrt{21}}{2}\right)^{4^{n-1}} + \left(\frac{5 - \sqrt{21}}{2}\right)^{4^{n-1}}, \quad n = 1, 2, \dots \;\square$$

*Nhận xét (Nguyễn Văn Mậu):* Tuyên dương đông đảo các bạn ở khắp các tỉnh, thành phố có lời giải đúng.

## Bài L1/444

*Một quả cầu nhỏ, đàn hồi nằm ở chân nêm có tiết diện là tam giác vuông cân $AOB$, cố định độ dài hai cạnh bên là $l$ (hình vẽ). Cần truyền cho quả cầu vận tốc $v_0$ bằng bao nhiêu hướng dọc mặt nêm để quả cầu rơi đúng điểm $B$ của nêm?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/l1-444.svg' | relative_url }}" alt="Hình vẽ Bài L1/444">
  <figcaption>Hình vẽ Bài L1/444</figcaption>
</figure>

- Chọn mốc thế năng ở mặt phẳng chứa cạnh $AB$. Gọi $v$ là vận tốc của quả cầu khi ở đỉnh $O$ của nêm. Áp dụng định luật bảo toàn cơ năng, ta có:

$$\frac{1}{2}mv_0^2 = \frac{1}{2}mv^2 + mgl\cos\alpha \Leftrightarrow \frac{1}{2}mv_0^2 = \frac{1}{2}mv^2 + mgl\frac{\sqrt{2}}{2} \Rightarrow v = \sqrt{v_0^2 - gl\sqrt{2}}.$$

Khi quả cầu tới $O$, nó tạo với phương ngang một góc $45^\circ$ với vận tốc $v$. Xét chuyển động của quả cầu theo hai trục $Ox$ và $Oy$ (hình vẽ):
- Theo trục $Oy$: $a_y = -\dfrac{g\sqrt{2}}{2}$; $v_y = v - \dfrac{g\sqrt{2}}{2}t$; $y = vt - \dfrac{g\sqrt{2}}{4}t^2$. Khi quả cầu chạm mặt $OB$ thì $y = 0 \Rightarrow t = \dfrac{2\sqrt{2}}{g}v$. Vận tốc ngay trước va chạm: $v_y = -v$. Do va chạm đàn hồi, khoảng thời gian giữa hai lần va chạm liên tiếp trên mặt $OB$ là $t = \dfrac{2\sqrt{2}}{g}v$.
- Theo trục $Ox$: $a_x = \dfrac{g\sqrt{2}}{2}$. Quãng đường quả cầu đi được dọc trục $Ox$ sau các va chạm liên tiếp thỏa mãn $x_1 : x_2 : x_3 : \dots : x_n = 1 : 3 : 5 : \dots : (2n - 1)$ ($n \in \mathbb{N}^*$), với

$$x_1 = \frac{1}{2}a_x t^2 = \frac{2\sqrt{2}(v_0^2 - gl\sqrt{2})}{g}.$$

Điều kiện để quả cầu rơi trúng điểm $B$:

$$x_1 + x_2 + \dots + x_n = [1 + 3 + 5 + \dots + (2n - 1)]x_1 = n^2 x_1 = l \Leftrightarrow n^2 \frac{2\sqrt{2}(v_0^2 - gl\sqrt{2})}{g} = l \Rightarrow v_0 = \sqrt{\frac{(4n^2 + 1)gl}{2\sqrt{2}n^2}}. \;\square$$

*Nhận xét (Đặng Thanh Hải):* Một số bạn giải không tổng quát, chỉ xét trường hợp duy nhất quả cầu bay từ $O$ rơi đúng điểm $B$ mà không xét trường hợp nảy $n$ lần trên $OB$. Tuyên dương các bạn có lời giải đúng và đầy đủ ở Hà Tĩnh, Gia Lai, Hòa Bình, Đồng Tháp, Nghệ An, Bình Phước, Thái Nguyên.

## Bài L2/444

*Cho mạch điện như hình vẽ, trong đó nguồn điện có hiệu điện thế $U$ không đổi, $R_b$ là biến trở và $R_b > R_2$. Di chuyển con chạy $C$ trên biến trở thì thấy số chỉ của ampe kế $A$ thay đổi từ $0{,}08\text{ A}$ đến $0{,}2\text{ A}$ và số chỉ của vôn kế $V$ thay đổi từ $16\text{ V}$ đến $20{,}8\text{ V}$. Xác định giá trị của $U, R_1, R_2$ và $R_b$. Cho biết các dụng cụ đo là lí tưởng. Bỏ qua điện trở của nguồn điện và dây nối.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/l2-444.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/444">
  <figcaption>Sơ đồ mạch điện Bài L2/444</figcaption>
</figure>

Gọi $I_1$ là cường độ dòng điện qua $R_1$, $y$ và $x$ lần lượt là điện trở của hai đoạn mạch $CD$ và $CM$ ($0 \le x, y \le R_b$). Ta có:

$$U = U_V + I_A \cdot R_2. \tag{1}$$

Vì $U$ không đổi nên từ $(1)$ suy ra khi $U_V$ đạt giá trị lớn nhất thì $I_A$ nhỏ nhất và ngược lại. Từ đó ta được: $U = 16 + 0{,}2 R_2$ $(2)$ và $U = 20{,}8 + 0{,}08 R_2$ $(3)$. Giải hệ $(2)$ và $(3)$ ta được $U = 24\text{ V}$ và $R_2 = 40\,\Omega$.

Điện trở của cả đoạn mạch là: $R_{MN} = y + \dfrac{(x + R_2)R_1}{x + R_2 + R_1} = \dfrac{y(x + R_2) + (R_b + R_2)R_1}{x + R_2 + R_1}$.

$$I_A = I_{tm} \cdot \frac{R_1}{x + R_2 + R_1} = \frac{UR_1}{y(x + R_2) + (R_b + R_2)R_1}. \tag{4}$$

Vì $U, R_1, R_2, R_b$ không đổi nên từ $(4)$ suy ra:
- $I_A$ đạt cực đại khi $y(x + R_2)$ nhỏ nhất, tức $y(x + R_2) = 0$. Suy ra $I_{A\max} = \dfrac{U}{R_b + R_2} \Rightarrow R_b = 80\,\Omega$.
- $I_A$ đạt cực tiểu khi $y(x + R_2)$ lớn nhất. Vì $y + (x + R_2) = R_b + R_2 = 120$ không đổi nên tích lớn nhất khi $y = x + R_2 \Rightarrow 80 - x = x + 40 \Rightarrow x = 20\,\Omega, y = 60\,\Omega$.

Thay các giá trị vào $(4)$ ta được: $I_{A\min} = 0{,}08 = \dfrac{24 R_1}{60(20 + 40) + (80 + 40)R_1} \Rightarrow R_1 = 20\,\Omega$. $\square$

*Nhận xét (Nguyễn Xuân Quang):* Bạn Nguyễn Văn Hùng (11B, THPT chuyên Quang Trung, Bình Phước) có lời giải đúng.
