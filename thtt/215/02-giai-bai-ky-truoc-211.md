---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/211 – Bài T10/211 và L1/211 – L2/211)"
slug: "02-giai-bai-ky-truoc-211"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 215
month: "5"
year: 1995
magazine_pages: "4–9"
pages: "4–9"
lang: vi
permalink: /thtt/215/02-giai-bai-ky-truoc-211/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kì trước">
</figure>

## Bài T1/211

**Đề bài:** Giải phương trình
$$x^2 + \frac{y^2}{2} - \frac{3}{2}z^2 + 2x + 4y + 7 - \sqrt{(2x^2 + y^2 + 6y + 10)(-3z^2 + 4x + 2y + 4)} = 0.$$

**Lời giải** *(của Trần Quang Bình, 9M, Phước Vân, Cần Đước, Long An)*:

Viết lại phương trình dưới dạng:
$$\frac{(2x^2 + y^2 + 6y + 10) + (-3z^2 + 4x + 2y + 4)}{2} = \sqrt{(2x^2 + y^2 + 6y + 10)(-3z^2 + 4x + 2y + 4)}.$$

Điều kiện có nghĩa của phương trình là $(2x^2 + y^2 + 6y + 10)(-3z^2 + 4x + 2y + 4) \ge 0$.

Nhưng ta thấy $A = 2x^2 + y^2 + 6y + 10 = 2x^2 + (y + 3)^2 + 1 > 0$ $(1)$, nên suy ra $-3z^2 + 4x + 2y + 4 \ge 0$.
- Nếu $B = -3z^2 + 4x + 2y + 4 = 0$ thì phương trình vô nghiệm.
- Vậy $B = -3z^2 + 4x + 2y + 4 > 0$ $(2)$.

Nên áp dụng bất đẳng thức Côsi cho hai số dương $A, B$: $\dfrac{A + B}{2} \ge \sqrt{AB}$, dấu "$=$" xảy ra khi và chỉ khi $A = B$.

Vậy ta có:
$$2x^2 + y^2 + 6y + 10 = -3z^2 + 4x + 2y + 4 \Leftrightarrow (2x^2 - 4x + 2) + (y^2 + 4y + 4) + 3z^2 = 0$$
$$\Leftrightarrow 2(x - 1)^2 + (y + 2)^2 + 3z^2 = 0.$$
Từ đó suy ra $(x - 1)^2 = 0$ hay $x = 1$; $(y + 2)^2 = 0$ hay $y = -2$; $3z^2 = 0$ hay $z = 0$.

Vậy $(x = 1,\; y = -2,\; z = 0)$ là nghiệm của phương trình.

**Nhận xét:** 1. Rất nhiều bạn giải bài này và tuyệt đại bộ phận là có lời giải đúng. 2. Nhắc lại các bạn rằng Bất đẳng thức Côsi là bất đẳng thức cho *hai số dương*. *(Tố Nguyên)*

---

## Bài T2/211

**Đề bài:** Ba số dương có tổng bằng đơn vị. Chứng minh rằng tổng của hai trong ba số đó không bé hơn $16$ lần tích của cả ba số đó.

**Lời giải:** Gọi $a, b, c$ là ba số dương đã cho, $a + b + c = 1$. Ta chứng minh $a + b \ge 16abc$.

Ta có:
$$1 = [c + (1 - c)]^2 \ge 4c(1 - c) = 4c(a + b),$$
suy ra $a + b \ge 4c(a + b)^2$. Lại có $(a + b)^2 \ge 4ab$. Từ đó suy ra $a + b \ge 16abc$.

Dấu đẳng thức xảy ra khi và chỉ khi $\begin{cases} c = 1 - c \\ a = b \end{cases} \Leftrightarrow \begin{cases} c = 1/2, \\ a = b = 1/4. \end{cases}$

**Nhận xét:** Bài này được rất đông các bạn tham gia giải theo nhiều cách khác nhau; nhiều bạn quên không chỉ ra khi nào xảy ra dấu đẳng thức. Các lời giải tốt tiêu biểu đến từ các địa phương Thanh Hóa, Hải Phòng, Thái Bình, Hà Nội, Hà Tĩnh, Vĩnh Long, Vĩnh Phú, Nam Hà, Hà Bắc... *(Đặng Hùng Thắng)*

---

## Bài T3/211

**Đề bài:** Giả sử $p$ là số nguyên tố lẻ. Đặt $m = \dfrac{9^p - 1}{8}$. Chứng minh rằng $m$ là một hợp số lẻ, không chia hết cho $3$ và $3^{m-1} \equiv 1 \pmod m$.

**Lời giải:** Ta có $m = \left(\dfrac{3^p - 1}{2}\right)\left(\dfrac{3^p + 1}{2}\right) = ab$; dễ thấy $a, b$ đều nguyên dương lớn hơn $1$ do đó $m$ là hợp số.

Lại có $m = 9^{p-1} + 9^{p-2} + \dots + 1$, suy ra $m$ lẻ và chia $3$ dư $1$.

Theo định lí Fecma nhỏ $9^p - 9 \;\vdots\; p$; vì $(p, 8) = 1$ nên $9^p - 9 \;\vdots\; 8p$ hay $m - 1 = \dfrac{9^p - 9}{8} \;\vdots\; p$. Vì $m - 1$ chẵn nên cũng có $m - 1 \;\vdots\; 2p$. Do đó:
$$3^{m-1} - 1 \;\vdots\; 3^{2p} - 1 = 8 \cdot \frac{9^p - 1}{8} = 8m \;\vdots\; m.$$

**Nhận xét:** 1) Nhiều bạn tham gia giải bài này có lời giải tốt (tại Hà Nội, Thanh Hóa, Nam Định, Quảng Ngãi, Nghệ An, Bắc Thái...). Hoan nghênh bạn *Nguyễn Minh Phương* (9A, cấp II Minh Phương, Việt Trì, Vĩnh Phú) đã đề xuất và giải đúng bài toán tổng quát: *"Giả sử $p$ là số nguyên tố lẻ, $a$ là số nguyên lớn hơn $1$. Đặt $m = \dfrac{a^{2p} - 1}{a^2 - 1}$, khi đó $m$ là hợp số lẻ không chia hết cho $a$. Ngoài ra nếu $a^2 - 1 \not\vdots p$ thì $a^{m-1} \equiv 1 \pmod m$."*

2) Đáng tiếc có hai bạn đã mắc sai lầm khi cho rằng theo định lí Fécma nếu $(m, 3) = 1$ thì $3^{m-1} \equiv 1 \pmod m$. Định lí Fécma nhỏ chỉ khẳng định điều này đúng với $m$ là số nguyên tố. Bài toán của ta là một ví dụ cho thấy điều ngược lại của định lí Fécma là không đúng: nếu $(m, 3) = 1$ và $3^{m-1} \equiv 1 \pmod m$ thì không nhất thiết $m$ là số nguyên tố. Các bạn hãy xem thêm bài *"Định lí Fecma nhỏ và số Camical"* trong Tạp chí THTT 3(213)/1995. *(Đặng Hùng Thắng)*

---

## Bài T4/211

**Đề bài:** Cho tam giác $ABC$. Dựng về phía ngoài tam giác $ABC$ các tam giác đều $BCA'$, $CAB'$, $ABC'$. Gọi $M, N, P$ là các trung điểm của các đoạn thẳng $CA'$, $AB'$, $AC'$ tương ứng. Chứng minh rằng $MN = CP$ và góc giữa các đường thẳng $MN$ và $CP$ bằng $60^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/figures/fig-02-t4-211.svg' | relative_url }}" alt="Hình vẽ bài T4/211 — Ba tam giác đều dựng ngoài tam giác ABC">
  <figcaption>Hình vẽ bài T4/211</figcaption>
</figure>

**Hướng dẫn giải** *(theo cách giải của Phạm Huy Tùng, 9A, Bế Văn Đàn, Hà Nội)*:

Gọi $R$ và $Q$ là trung điểm của $BC$ và $AC$. Ta có $NQ = \dfrac{1}{2} B'C = \dfrac{1}{2} AC = AQ$.

Mà $\widehat{B'AC} = 60^\circ$, suy ra $\triangle NAQ$ đều. Do đó $\widehat{NQA} = 60^\circ$ và $NQ = AN$ $(1)$.

Từ đó $\widehat{NQR} = 60^\circ + 180^\circ - \widehat{A}$. Lại có $\widehat{PAN} = 360^\circ - 120^\circ - \widehat{A}$, nên $\widehat{NQR} = \widehat{PAN}$ $(2)$.

Do $C'P = PA$ và $\triangle C'AB$ đều ta có $PA = \dfrac{1}{2} AB = QR$ $(3)$. Từ $(1), (2), (3)$ có $\triangle PAN = \triangle RQN$. Rút ra $PN = NR$ và $\widehat{PNA} = \widehat{RNQ} \Rightarrow \widehat{PNR} = 60^\circ \Rightarrow \triangle PNR$ đều.

Tức là có $PR = RN$ và $\widehat{PRN} = 60^\circ$.

Xét 2 tam giác $PRC$ và $NRM$ có: $RM = \dfrac{1}{2} BA' = RC$, $\widehat{CRM} = 60^\circ$, $\widehat{PNR} = 60^\circ \Rightarrow \widehat{PRC} = \widehat{NRM}$. Và $NR = PR$ nên $\triangle PRC = \triangle NRM$. Suy ra $PC = NM$ $(4)$.

Theo trên $\widehat{NMR} = \widehat{PCR} \Rightarrow ORMC$ là tứ giác nội tiếp, suy ra $\widehat{MOC} = \widehat{MRC} = 60^\circ$ $(5)$.

Từ $(4)$ và $(5)$ có kết quả cần chứng minh.

**Nhận xét:** Rất đông học sinh THCS trên cả nước (Bạc Liêu, Minh Hải, Vĩnh Long, TP Hồ Chí Minh, Bà Rịa – Vũng Tàu, Đồng Nai, Bình Định, Quảng Ngãi, Quảng Nam – Đà Nẵng, Thừa Thiên – Huế, Quảng Bình, Hà Tĩnh, Nghệ An, Thanh Hóa, Nam Hà, Hà Nội, Vĩnh Phú, Hải Hưng, Hà Tây, Hà Bắc, Thái Bình, Hải Phòng, Quảng Ninh) đã gửi lời giải tốt cho bài toán này. *(Vũ Kim Thủy)*

---

## Bài T5/211

**Đề bài:** Cho tam giác nhọn $ABC$. Các đường cao $AA_1, BB_1, CC_1$ cắt nhau tại $H$. Đường tròn ngoại tiếp tứ giác $CA_1HB_1$ cắt trung tuyến $CM$ của tam giác $ABC$ tại $T$. Trung tuyến $CM_1$ của tam giác $CA_1B_1$ cắt đường tròn ngoại tiếp tam giác $ABC$ tại $T_1$. Chứng minh $T$ và $T_1$ đối xứng với nhau qua $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/figures/fig-03-t5-211.svg' | relative_url }}" alt="Hình vẽ bài T5/211 — Tam giác nhọn ABC và hai điểm T, T1 đối xứng qua AB">
  <figcaption>Hình vẽ bài T5/211</figcaption>
</figure>

**Lời giải:** Gọi $O$ là trung điểm của $HC$, ta có $O$ là tâm đường tròn ngoại tiếp tứ giác $CA_1HB_1$.

Từ các tam giác cân $MA_1B$, $OA_1H$, ta có:
$$\widehat{MA_1B} = \widehat{MBA_1} = 90^\circ - \widehat{HCA_1} = \widehat{CHA_1} = \widehat{OA_1H}.$$
Mà $\widehat{MA_1B} + \widehat{MA_1A} = 90^\circ$ nên $\widehat{OA_1H} + \widehat{MA_1A} = 90^\circ$, hay $MA_1$ là tiếp tuyến của $(O)$. Suy ra $MA^2 = MA_1^2 = MT \cdot MC$, và $\triangle MAT \sim \triangle MCA$ $(1)$.

Ta có $\dfrac{CA_1}{CA} = \cos\widehat{ACB} = \dfrac{CB_1}{CB}$ nên $\triangle CA_1B_1 \sim \triangle CAB$ và $\dfrac{CA_1}{CA} = \dfrac{A_1M_1}{AM}$, $\widehat{CA_1M_1} = \widehat{CAM}$. Do đó $\triangle CM_1A_1 \sim \triangle CMA$, và $\widehat{M_1CA_1} = \widehat{ACM}$ $(2)$.

Mà $\widehat{M_1CA_1} = \widehat{T_1AB}$ (nội tiếp chắn cung $T_1B$) $(3)$. Từ $(1), (2), (3)$, ta có $\widehat{TAM} = \widehat{T_1AB}$.

Chứng minh tương tự, ta cũng có $\widehat{TBM} = \widehat{T_1BA}$. Suy ra các tia $AT, BT$ theo thứ tự đối xứng với các tia $AT_1, BT_1$ qua $AB$, và ta có đpcm.

**Nhận xét:** Có 48 bài giải và đều giải đúng. Các lời giải tốt gồm có *Phạm Huy Tùng* (Hà Nội), *Bùi Việt Hà* (Hà Nội), *Nguyễn Anh Tuấn* (Nghệ An), *Lê Quang Nắm* (Quảng Ngãi). *(Đặng Viễn)*

---

## Bài T6/211

**Đề bài:** Chứng tỏ rằng với $n$ số nguyên dương phân biệt $a_1, a_2, \dots, a_n$ ta có bất đẳng thức sau đây là đúng:
$$\sum_{k=1}^{n} a_k^3 \ge \left(\sum_{k=1}^{n} a_k\right)^2 \qquad (1)$$

**Lời giải** *(của đa số các bạn)*: Với $n = 1$, ta có $a_1^3 \ge a_1^2$. Bất đẳng thức này đúng vì $a_1$ là số nguyên dương.

Giả sử bất đẳng thức $(1)$ đúng với $n = m$. Ta chứng minh bất đẳng thức cũng đúng với $n = m + 1$ số $a_1, a_2, \dots, a_m, x$; không mất tính tổng quát, có thể coi $1 \le a_1 < a_2 < \dots < a_m < x$.

Ta cần chứng minh bất đẳng thức:
$$\sum_{k=1}^{m} a_k^3 + x^3 \ge \left(\sum_{k=1}^{m} a_k + x\right)^2$$
hay
$$\sum_{k=1}^{m} a_k^3 + x^3 \ge \left(\sum_{k=1}^{m} a_k\right)^2 + 2x\sum_{k=1}^{m} a_k + x^2.$$
Theo giả thiết quy nạp thì $\sum_{k=1}^{m} a_k^3 \ge \left(\sum_{k=1}^{m} a_k\right)^2$. Vậy chỉ cần chứng minh:
$$x^3 \ge x^2 + 2x\sum_{k=1}^{m} a_k \iff x^2 \ge x + 2\sum_{k=1}^{m} a_k.$$
Do $a_k \in \{1, 2, \dots, x - 1\}$ nên:
$$x + 2\sum_{k=1}^{m} a_k \le x + 2(1 + 2 + \dots + (x - 1)) = x + 2 \cdot \frac{x(x - 1)}{2} = x^2 \quad (\text{đpcm}).$$

**Nhận xét:** Hầu hết các bạn gửi bài đến đều giải theo phương pháp quy nạp theo kiểu như đã trình bày. *(Nguyễn Văn Mậu)*

---

## Bài T7/211

**Đề bài:** Cho dãy $\{a_n\}$ xác định bởi $a_1 = \dfrac{3}{\sqrt{6}}$ và $a_{n+1} = 24a_n^3 - 12\sqrt{6}a_n^2 + 15a_n - \sqrt{6}$, $\forall n \ge 1$. Xác định công thức tổng quát của $a_n$.

**Lời giải:** Với mỗi $n \in \mathbb{N}^*$ đặt $b_n = a_n\sqrt{6} - 1$. Từ dãy $\{a_n\}$ ta có dãy $\{b_n\}$ được xác định như sau: $b_1 = 2$ và $b_{n+1} = 4b_n^3 + 3b_n$, $\forall n \ge 1$.

Xét phương trình $x^2 - 4x - 1 = 0$ $(1)$. Dễ thấy $(1)$ có hai nghiệm phân biệt $x_1 = 2 - \sqrt{5}$ và $x_2 = 2 + \sqrt{5}$. Ta sẽ chứng minh:
$$b_n = \frac{1}{2}\left(x_1^{3^{n-1}} + x_2^{3^{n-1}}\right), \quad \forall n \ge 1 \qquad (2)$$
bằng phương pháp quy nạp theo $n$.

Với $n = 1$ ta có $b_1 = \dfrac{1}{2}(x_1 + x_2) = 2$ (theo định lí Viét) và như vậy $(2)$ đúng với $n = 1$.

Giả sử $(2)$ đúng với $n = k \ge 1$. Ta sẽ chứng minh $(2)$ cũng đúng với $n = k + 1$. Thật vậy, ta có:
$$b_{k+1} = 4b_k^3 + 3b_k = \frac{1}{2}\left(x_1^{3^{k-1}} + x_2^{3^{k-1}}\right)^3 + \frac{3}{2}\left(x_1^{3^{k-1}} + x_2^{3^{k-1}}\right)$$
$$= \frac{1}{2}\left(x_1^{3^k} + x_2^{3^k}\right) + \frac{3}{2}\left(x_1^{3^{k-1}} + x_2^{3^{k-1}}\right)\left(x_1^{3^{k-1}} x_2^{3^{k-1}} + 1\right) = \frac{1}{2}\left(x_1^{3^k} + x_2^{3^k}\right)$$
(do $x_1 x_2 = -1$ và $3^{k-1}$ là số lẻ $\forall k \ge 1$).

Điều vừa nhận được cho thấy $(2)$ đúng với $n = k + 1$. Và vì vậy, theo nguyên lí quy nạp, $(2)$ được chứng minh. Từ đó:
$$a_n = \frac{1}{\sqrt{6}}(b_n + 1) = \frac{1}{2\sqrt{6}}\left[(2 - \sqrt{5})^{3^{n-1}} + (2 + \sqrt{5})^{3^{n-1}} + 2\right], \quad \forall n \ge 1.$$

**Nhận xét:** Có nhiều bạn gửi lời giải cho bài toán và tất cả đều có lời giải như trên đã trình bày. *(Nguyễn Khắc Minh)*

---

## Bài T8/211

**Đề bài:** Cho tứ giác lồi $ABCD$. Chứng minh rằng:
$$\tan\frac{A}{4} + \tan\frac{B}{4} + \tan\frac{C}{4} + \tan\frac{D}{4} + \frac{16}{4 + \tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2} + \tan\dfrac{D}{2}} < 4.$$

**Lời giải:** Với $x, y, z, t > 0$ thì $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} + \dfrac{1}{t} \ge \dfrac{16}{x + y + z + t}$. Mà tứ giác $ABCD$ lồi nên $0 < \dfrac{A}{2}, \dfrac{B}{2}, \dfrac{C}{2}, \dfrac{D}{2} < \dfrac{\pi}{2}$, suy ra $\tan\dfrac{A}{2}, \tan\dfrac{B}{2}, \tan\dfrac{C}{2}, \tan\dfrac{D}{2} > 0$, và ta có:
$$\frac{1}{1 + \tan\dfrac{A}{2}} + \frac{1}{1 + \tan\dfrac{B}{2}} + \frac{1}{1 + \tan\dfrac{C}{2}} + \frac{1}{1 + \tan\dfrac{D}{2}} \ge \frac{16}{4 + \tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2} + \tan\dfrac{D}{2}}.$$

Do đó, để có đpcm, chỉ cần chứng minh:
$$\left(\tan\frac{A}{4} + \frac{1}{1 + \tan\dfrac{A}{2}}\right) + \left(\tan\frac{B}{4} + \frac{1}{1 + \tan\dfrac{B}{2}}\right) + \left(\tan\frac{C}{4} + \frac{1}{1 + \tan\dfrac{C}{2}}\right) + \left(\tan\frac{D}{4} + \frac{1}{1 + \tan\dfrac{D}{2}}\right) < 4.$$

Ta sẽ chứng minh mỗi biểu thức trong dấu ngoặc đơn đều bé hơn $1$. Thật vậy, với biểu thức đầu tiên chẳng hạn, đặt $x = \tan\dfrac{A}{4} > 0$, ta có $\tan\dfrac{A}{2} = \dfrac{2x}{1 - x^2}$. Do $x > 0$ nên từ $1 + x^2 \ge 2x$, ta có $x + x^3 \ge 2x^2$, và:
$$\tan\frac{A}{4} + \frac{1}{1 + \tan\dfrac{A}{2}} = x + \frac{1 - x^2}{1 + 2x - x^2} = \frac{1 + x + x^2 - x^3}{1 + 2x - x^2} = \frac{1 + 2x - x^2 - (x + x^3 - 2x^2)}{1 + 2x - x^2} < \frac{1 + 2x - x^2}{1 + 2x - x^2} = 1$$
(chú ý $x \in (0, 1)$, nếu $x = 1$ thì $A = \pi$, vô lí; do đó $x + x^3 > 2x^2$). Vậy bài toán đã được chứng minh.

**Nhận xét:** Có 42 bạn gửi bài giải và tất cả đều giải đúng. Các lời giải tốt gồm có *Lê Quang Nắm* (Quảng Ngãi), *Phạm Huy Tùng* (Hà Nội), *Lê Tuấn Anh* (ĐHTH Hà Nội), *Nguyễn Ngọc Hưng* (Thanh Hóa). *(Đặng Viễn)*

---

## Bài T9/211

**Đề bài:** Cho hình chóp $SABCD$ có đáy $ABCD$ là một hình bình hành. Từ một điểm $M$ di động trên cạnh $SA$ dựng đường thẳng song song với $AD$ cắt $SD$ ở $N$. Trên cạnh $CD$ lấy điểm $Q$ sao cho $\dfrac{CQ}{CD} = \dfrac{SM}{SA}$. Tìm vị trí của $M$ trên $SA$ để tam giác $MNQ$ có diện tích lớn nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/figures/fig-04-t9-211.svg' | relative_url }}" alt="Hình vẽ bài T9/211 — Hình chóp SABCD và tam giác MNQ">
  <figcaption>Hình vẽ bài T9/211</figcaption>
</figure>

**Lời giải** *(theo lời giải của Trương Cao Dũng, lớp 9T Năng khiếu Bỉm Sơn, Thanh Hóa và nhiều bạn khác)*:

Vì $MN \parallel AD$ nên $\dfrac{SM}{SA} = \dfrac{SN}{SD}$, và theo giả thiết $\dfrac{SM}{SA} = \dfrac{CQ}{CD}$, ta suy ra:
$$\frac{SN}{SD} = \frac{CQ}{CD} \Rightarrow NQ \parallel SC.$$

Ta có:
$$S(\triangle MNQ) = \frac{1}{2} MN \cdot NQ \sin\widehat{MNQ} = \frac{1}{2} MN \cdot NQ \sin\varphi,$$
trong đó $\varphi = \widehat{BCS}$ (vì $BC \parallel AD \parallel MN$ và $CS \parallel NQ$).

Suy ra:
$$S(\triangle MNQ) = \max \iff MN \cdot NQ = \max \iff \frac{MN}{AD} \cdot \frac{NQ}{SC} = \max.$$
Nhưng $\dfrac{MN}{AD} + \dfrac{NQ}{SC} = \dfrac{SN}{SD} + \dfrac{ND}{SD} = 1$.

Do đó:
$$S(\triangle MNQ) = \max = \frac{1}{4} S(\triangle SBC) \iff \frac{MN}{AD} = \frac{SM}{SA} = \frac{1}{2} \iff M \text{ là trung điểm } SA.$$

**Nhận xét:** Có tất cả 84 bạn tham gia giải bài này, hầu hết cho lời giải đúng, trừ 1 bạn. Đại đa số đã chỉ ra giá trị lớn nhất của diện tích tam giác $MNQ$ bằng $\dfrac{1}{4}$ diện tích tam giác $SBC$ khi và chỉ khi $M$ là trung điểm của $SA$. Tuy nhiên cũng khá nhiều bạn ($> 10$) chưa chỉ ra được cụ thể giá trị lớn nhất của $S(\triangle MNQ)$ bằng bao nhiêu. *(Nguyễn Đăng Phát)*

---

## Bài T10/211

**Đề bài:** Cho đường tròn $v(O, R)$ và dây cung $BC$ cố định. Một điểm $A$ chuyển động trên cung $\widehat{BXC}$ của đường tròn đó. Gọi $H$ là trực tâm của tam giác $ABC$. Tìm quỹ tích hình chiếu (vuông góc) $M$ của $H$ trên đường phân giác trong của góc $\widehat{BAC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/figures/fig-05-t10-211-h1.svg' | relative_url }}" alt="Hình 1 bài T10/211 — Trường hợp A trên cung lớn BJC">
  <figcaption>Hình 1 (A trên cung lớn $\widehat{BJC}$)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/figures/fig-06-t10-211-h2.svg' | relative_url }}" alt="Hình 2 bài T10/211 — Trường hợp A trên cung nhỏ BJC">
  <figcaption>Hình 2 (A trên cung nhỏ $\widehat{BJC}$)</figcaption>
</figure>

**Lời giải** *(dựa theo lời giải của Nhữ Quý Thơ, lớp 11T, Lam Sơn, Thanh Hóa)*:

Gọi $I$ và $J$ lần lượt là các giao điểm của các đường phân giác trong và ngoài góc $\widehat{BAC}$ với đường tròn $v(O, R)$; $O'$ là chân đường vuông góc từ $O$ xuống $BC$ ($OO' \perp BC$), cũng là trung điểm của dây cung $BC$, và đặt $OO' = d$. Thế thì $IJ$ là một đường kính của $(v)$ và vuông góc với $BC$.

Theo một tính chất đã biết về trực tâm của tam giác, thì $H$ là trực tâm của tam giác $ABC \iff \overrightarrow{AH} = 2\overrightarrow{OO'} = \text{const}$ *(xem các hình 1 và 2)*.

Gọi $K$ là giao điểm của các đường thẳng $HM$ và $IJ$, trong đó $M = (HM) \perp (AI)$ là hình chiếu của $H$ trên $(AI)$. Thế thì $AJKH$ là một hình bình hành vì $AH \parallel JK$ (do cùng $\perp$ với $BC$) và $HK \parallel AJ$ (do cùng $\perp$ với $AI$). Dễ thấy rằng:
$$(HM) \ni K, \quad (HM) \perp (AI) \ni M \iff \overrightarrow{JK} = \overrightarrow{AH} = 2\overrightarrow{OO'} = \text{const}$$
$$\iff \frac{\overline{IM}}{\overline{IA}} = \frac{\overline{IK}}{\overline{IJ}} = 1 \mp \frac{d}{R} \; (\lessgtr 1) = k$$
(trong đó $d$ là khoảng cách từ $O$ đến $BC$; $k = 1 \mp \dfrac{d}{R} \lessgtr 1$ tùy theo cung $\widehat{BXC}$ — cũng tức là cung $\widehat{BJC}$ — lớn hơn hay nhỏ hơn nửa đường tròn).

Từ đó suy ra quỹ tích của $M$ là cung tròn $\widehat{M_1KM_2}$, ảnh của cung $\widehat{BJC}$ của đường tròn $v(O, R)$ trong phép vị tự $V_{I, k}$, tâm $I$ tỉ số $k = \dfrac{IK}{IJ} = 1 \mp \dfrac{d}{R}$, trong đó $M_1 \in \text{tia } [IB)$, $M_2 \in \text{tia } [IC)$ sao cho $IM_1 = IM_2 = k \cdot IB$. Dễ thấy rằng $\{M\}$ là cung $\widehat{M_1KM_2} \setminus \{M_1, M_2\}$ của đường tròn tâm $O'$, đường kính $IK$ và bán kính $\rho = O'I = O'K = R \mp d$.

**Nhận xét:**
1. Nếu điểm $A$ chuyển động trên cả đường tròn $v(O, R)$ đã cho thì $\{M\}$ là hai cung của hai đường tròn đồng tâm $O'$, bán kính lần lượt là $\rho = R \mp d$, trong đó $d = OO'$ là khoảng cách từ $O$ đến $BC$.
2. Tóm lại: $\{M\} = \widehat{M_1KM_2} \setminus \{M_1, M_2\}$.
3. Rất tiếc nhiều bạn kết luận vội vàng cho rằng $\{M\}$ là cả đường tròn hoặc nửa đường tròn tâm $O'$ có hai đầu mút trên dây cung $BC$, do không chứng minh đầy đủ phần đảo và không thấy được $M$ là ảnh của $A$ trong phép vị tự $V_{I, k}$ với $A$ chỉ chuyển động trên cung $\widehat{BJC}$, đồng thời nhiều bạn không loại hai điểm $M_1$ và $M_2$. *(Nguyễn Đăng Phát)*

---

## Bài L1/211

**Đề bài:** Cho mạch điện như hình vẽ: $R$ và $C$ đã biết. Hỏi tần số góc $\omega$ của dòng điện xoay chiều bằng mấy để điện áp ra cùng pha với điện áp vào? Tìm tỉ số giữa các hiệu điện thế hiệu dụng vào và ra.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/figures/fig-07-l1-211.svg' | relative_url }}" alt="Hình vẽ bài L1/211 — Mạch điện xoay chiều RC">
  <figcaption>Mạch điện bài L1/211</figcaption>
</figure>

**Hướng dẫn giải:** Vẽ giản đồ véctơ theo kiểu ghép với các chú ý như sau: $i_R$ cùng pha với $u_{AB}$, $i_C$ sớm pha $\dfrac{\pi}{2}$ so với $u_{AB}$; $u_{DA}$ cùng pha với $i$, còn $u_{MD}$ trễ pha $\dfrac{\pi}{2}$ so với $i$ (cũng là so với $u_{DA}$):
$$\vec{I} = \vec{I}_C + \vec{I}_R; \qquad \vec{U}_{MA} = \vec{U}_{MD} + \vec{U}_{DA}; \qquad \vec{U}_{MN} = \vec{U}_v = \vec{U}_{MA} + \vec{U}_{AB} = \vec{U}_{MA} + \vec{U}_r.$$

Muốn $\vec{U}_r$ cùng pha với $\vec{U}_v$, thì $\vec{U}_{MA}$ phải cùng pha với $\vec{U}_r$. Từ giản đồ véctơ suy ra $\dfrac{I_C}{I_R} = \dfrac{Z_C}{R}$ và $\dfrac{I_C}{I_R} = \dfrac{R}{Z_C}$.

Từ đó $\dfrac{Z_C}{R} = \dfrac{R}{Z_C} \Rightarrow Z_C = R \Rightarrow \omega = \dfrac{1}{CR}$.

Từ hình vẽ cũng suy ra $U_v = U_r + U_{MA} = 3U_r$.

**Nhận xét:** Các em có lời giải đúng và gọn tiêu biểu đến từ Vũng Tàu, Quảng Bình, Nghệ An, Thanh Hóa, Thái Bình, Huế và Vĩnh Phú. *(MT)*

---

## Bài L2/211

**Đề bài:** Một chất điểm $A$, khối lượng $m$ được treo trên hai dây $AB, AC$. Các điểm $B, C$ cố định, các dây $AB, AC$ có khối lượng không đáng kể và độ dài không đổi $AB = AC = l$; tam giác $ABC$ có góc $A$ bằng $120^\circ$ và ở vị trí cân bằng dây $AB$ nằm ngang.
a) Tính lực căng của các dây $AB, AC$ khi hệ thống cân bằng; biết trọng lượng $P = mg$ của chất điểm $A$.
b) Tính chu kì của những dao động biên độ nhỏ của hệ thống.

**Hướng dẫn giải:**
a) Vẽ hình, biểu diễn các lực tác dụng lên $A$; từ điều kiện cân bằng suy ra lực căng dây $AB$ là $F_1 = \dfrac{P}{\sqrt{3}}$ và lực căng dây $AC$ là $F_2 = \dfrac{2P}{\sqrt{3}}$.

b) Khi hệ thống dao động, $A$ chuyển động trên một cung tròn trong một mặt phẳng tạo với phương thẳng đứng một góc $30^\circ$. Hình chiếu của $\vec{g}$ lên mặt phẳng đó là $g' = g\cos 30^\circ = g\dfrac{\sqrt{3}}{2}$, với bán kính quỹ đạo $l' = \dfrac{l}{2}$. Do đó chu kì dao động là:
$$T = 2\pi\sqrt{\frac{l'}{g'}} = 2\pi\sqrt{\frac{l}{g\sqrt{3}}}.$$

**Nhận xét:** Các em có lời giải đúng và gọn tiêu biểu đến từ Nam Hà, Quảng Bình, Thái Bình và Vĩnh Phú. *(MT)*
