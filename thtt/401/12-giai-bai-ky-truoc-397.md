---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 397)"
slug: "12-giai-bai-ky-truoc-397"
section: "Giải bài kì trước"
author: "Việt Hải, Nguyễn Xuân Bình, Trần Hữu Nam, Phan Thị Minh Nguyệt, Phạm Thị Bạch Ngọc, Hồ Quang Vinh, Nguyễn Anh Dũng, Nguyễn Thanh Hồng, Nguyễn Minh Hà, Đặng Hùng Thắng, Nguyễn Văn Mậu, Nguyễn Minh Đức, Nguyễn Xuân Quang, Nguyễn Văn Thuận"
issue: 401
month: "11"
year: 2010
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/401/12-giai-bai-ky-truoc-397/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/397
*So sánh hai phân số $A = \dfrac{1010^{1010}}{2010^{2010}}$ và $B = \dfrac{2010^{2010}}{3010^{3010}}$.*

**Lời giải.** Ta có

$$A\cdot 2010^{1000} = \frac{1010^{1010}\cdot 2010^{1000}}{2010^{2010}} = \left(\frac{101}{201}\right)^{1010}; \qquad B\cdot 2010^{1000} = \frac{2010^{2010}\cdot 2010^{1000}}{3010^{3010}} = \left(\frac{201}{301}\right)^{3010}.$$

Từ $\dfrac{101}{201} > \dfrac{1}{2} > \dfrac{40401}{90601} = \left(\dfrac{201}{301}\right)^2$ và $\dfrac{201}{301} < 1$, ta có

$$\left(\frac{101}{201}\right)^{1010} > \left(\frac{201}{301}\right)^{2\times 1010} = \left(\frac{201}{301}\right)^{2020} > \left(\frac{201}{301}\right)^{3010}.$$

Suy ra $A = \left(\dfrac{101}{201}\right)^{1010}\cdot\dfrac{1}{2010^{1000}} > \left(\dfrac{201}{301}\right)^{3010}\cdot\dfrac{1}{2010^{1000}} = B$, hay $A > B$. $\square$

*Nhận xét:* Nhiều bạn lớp 6 ở Vĩnh Phúc, Hà Nội, Hà Nam, Quảng Ngãi, TP. Hồ Chí Minh, Bến Tre có lời giải gọn. *(Việt Hải)*

---

### Bài T2/397
*Cho tam giác $ABC$ có $\widehat{BAC} \ge 60^\circ$. Chứng minh rằng $AB + AC \le 2BC$.*

**Lời giải.**

*Trường hợp 1:* $\widehat{BAC} = 60^\circ$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/12-t2-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài T2/397">
  <figcaption>Hình 1 (T2/397)</figcaption>
</figure>

Vẽ phân giác $AE$ của góc $\widehat{BAC}$. Kẻ $BH \perp AE$, $CK \perp AE$ ($H, K$ thuộc tia $AE$). Các tam giác vuông $ABH$ và $ACK$ có $\widehat{BAH} = \widehat{CAK} = 30^\circ$ nên $BH = \dfrac{1}{2}AB$, $CK = \dfrac{1}{2}AC$. Suy ra

$$BH + CK = \frac{1}{2}(AB + AC) \Rightarrow AB + AC = 2(BH + CK). \quad (1)$$

Mặt khác $BH \le BE$; $CK \le CE \Rightarrow BH + CK \le BE + CE = BC$ (2). Từ (1) và (2) suy ra $AB + AC \le 2BC$. Đẳng thức xảy ra $\Leftrightarrow H \equiv E \equiv K \Leftrightarrow \triangle ABC$ đều.

*Trường hợp 2:* $\widehat{BAC} > 60^\circ$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/12-t2-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài T2/397">
  <figcaption>Hình 2 (T2/397)</figcaption>
</figure>

Trên $BC$ lấy điểm $B'$ sao cho $\widehat{CAB'} = 60^\circ$. Theo trường hợp 1, $AB' + AC \le 2B'C$ (3). Trong tam giác $ABB'$ ta có $AB - AB' < BB' < 2BB'$ (4). Từ (3) và (4) suy ra $AB + AC < 2BC$ (không xảy ra dấu bằng).

Tóm lại luôn có $AB + AC \le 2BC$; đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

*Nhận xét:* Ngoài cách trên, có thể dựa vào bổ đề "Nếu $\triangle ABC$ vuông tại $A$ có $\widehat{ABC} \ge 30^\circ$ thì $BC \le 2AC$". Tuyên dương các bạn có lời giải tốt ở Bắc Ninh, Vĩnh Phúc, Hải Phòng, Nghệ An, Quảng Ngãi, Ninh Bình. *(Nguyễn Xuân Bình)*

---

### Bài T3/397
*Tìm phần dư khi chia $3^{2^n}$ cho $2^{n+3}$, trong đó $n$ là số nguyên dương.*

**Lời giải.**

**Cách 1 (Quy nạp).** Ta chứng minh với mọi $n \in \mathbb{N}^*$, $3^{2^n}$ chia cho $2^{n+3}$ dư $2^{n+2} + 1$.
- Với $n = 1$: $3^2 = 9$ chia cho $2^4 = 16$ dư $9 = 2^3 + 1$ (đúng).
- Giả sử đúng với $n = k$: $3^{2^k} = 2^{k+3} A + 2^{k+2} + 1$ ($A \in \mathbb{N}^*$). Khi đó

$$3^{2^{k+1}} = \big(3^{2^k}\big)^2 = \big(2^{k+3} A + 2^{k+2} + 1\big)^2 = 2^{k+4}\big(2^{k+2} A^2 + 2^k + 2^{k+2} A + A\big) + 2^{k+3} + 1.$$

Vì $2^{k+3} + 1 < 2^{k+4}$ nên mệnh đề đúng với $n = k + 1$. Vậy phần dư là $2^{n+2} + 1$.

**Cách 2.** Viết

$$3^{2^n} = \big(3^{2^n} - 1\big) + 1 = (3 - 1)(3 + 1)(3^2 + 1)(3^{2^2} + 1)\cdots(3^{2^{n-1}} + 1) + 1.$$

Do $3^{2^k} + 1 \equiv 2 \pmod{4}$ ($\forall k \in \mathbb{N}^*$) nên mỗi thừa số $3^{2^k} + 1 = 2p_k$ ($p_k$ lẻ), suy ra $(3^2 + 1)(3^{2^2} + 1)\cdots(3^{2^{n-1}} + 1) = 2^{n-1}(2m + 1)$ ($m \in \mathbb{N}$). Vậy

$$3^{2^n} = 2\cdot 4\cdot 2^{n-1}(2m + 1) + 1 = m\cdot 2^{n+3} + 2^{n+2} + 1.$$

Vì $2^{n+2} + 1 < 2^{n+3}$ nên phần dư là $2^{n+2} + 1$. $\square$

*Nhận xét:* Đa số bạn đọc tìm đúng kết quả; khen ngợi các bạn có lời giải tốt ở Vĩnh Phúc, Hải Phòng, Nghệ An. *(Trần Hữu Nam)*

---

### Bài T4/397
*Cho tam giác $ABC$. Dựng hình bình hành $AMPN$ sao cho $M \in AB$, $N \in AC$ và $P$ nằm bên trong $\triangle ABC$. Gọi $Q = AP \cap BC$. Chứng minh $\dfrac{AM\cdot AN\cdot PQ}{AB\cdot AC\cdot AQ} \le \dfrac{1}{27}$ và xác định vị trí $P$ để dấu bằng xảy ra.*

**Lời giải.** Gọi $E, F$ lần lượt là giao điểm của $NP, MP$ với $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/12-t4-hinh.svg' | relative_url }}" alt="Hình vẽ Bài T4/397">
  <figcaption>Hình vẽ Bài T4/397</figcaption>
</figure>

Do $NE \parallel AB$, $MF \parallel AC$, theo định lí Thales ta có

$$\frac{AM}{AB} = \frac{FC}{BC}; \quad \frac{AN}{AC} = \frac{BE}{BC}; \quad \frac{PQ}{AQ} = \frac{EQ}{BQ} = \frac{FQ}{QC} = \frac{EQ + FQ}{BQ + QC} = \frac{EF}{BC}.$$

Suy ra $\dfrac{AM}{AB} + \dfrac{AN}{AC} + \dfrac{PQ}{AQ} = \dfrac{FC + BE + EF}{BC} = 1$.

Đặt $a = \dfrac{AM}{AB}$, $b = \dfrac{AN}{AC}$, $c = \dfrac{PQ}{AQ}$ ($a, b, c > 0, a + b + c = 1$). Theo BĐT Cauchy cho ba số dương: $a + b + c \ge 3\sqrt[3]{abc} \Rightarrow abc \le \dfrac{1}{27}$ (đpcm).

Dấu bằng xảy ra khi $a = b = c = \dfrac{1}{3}$, tức là $MN \parallel BC$ và $\dfrac{PQ}{AQ} = \dfrac{1}{3}$. Vì $AP$ đi qua trung điểm $MN$ nên $Q$ là trung điểm $BC$, suy ra $AQ$ là trung tuyến và $P$ là trọng tâm $\triangle ABC$. $\square$

*Nhận xét:* Mấu chốt bài toán là hệ thức $\dfrac{AM}{AB} + \dfrac{AN}{AC} + \dfrac{PQ}{AQ} = 1$ (cũng có thể chứng minh bằng tỉ số diện tích $\dfrac{S_{APC}}{S_{ABC}} + \dfrac{S_{APB}}{S_{ABC}} + \dfrac{S_{PBC}}{S_{ABC}} = 1$). Tuyên dương các bạn giải tốt ở Nghệ An, Vĩnh Phúc, Bắc Ninh, Hà Nội, Phú Thọ, Bến Tre, Nam Định. *(Phan Thị Minh Nguyệt)*

---

### Bài T5/397
*Giải phương trình $\left(x + \dfrac{5 - x}{\sqrt{x} + 1}\right)^2 = \dfrac{-192(\sqrt{x} + 1)}{5\sqrt{x} - x\sqrt{x}}$ (1).*

**Lời giải.** Điều kiện $x > 0$ và $x \ne 5$. Biến đổi phương trình:

$$\text{(1)} \Leftrightarrow \left(\frac{x\sqrt{x} + 5}{\sqrt{x} + 1}\right)^2 = \frac{-192(\sqrt{x} + 1)}{\sqrt{x}(5 - x)} \Leftrightarrow \left(5 - \frac{\sqrt{x}(5 - x)}{\sqrt{x} + 1}\right)^2 + \frac{192(\sqrt{x} + 1)}{\sqrt{x}(5 - x)} = 0.$$

Đặt $y = \dfrac{\sqrt{x}(5 - x)}{\sqrt{x} + 1}$ ($y \ne 0$), ta được

$$(5 - y)^2 + \frac{192}{y} = 0 \Leftrightarrow y^3 - 10y^2 + 25y + 192 = 0 \Leftrightarrow (y + 3)(y^2 - 13y + 64) = 0.$$

Vì $y^2 - 13y + 64 = (y - 6{,}5)^2 + 21{,}75 > 0$ nên $y = -3$. Khi đó

$$\frac{\sqrt{x}(5 - x)}{\sqrt{x} + 1} = -3 \Leftrightarrow -x\sqrt{x} + 8\sqrt{x} + 3 = 0.$$

Đặt $t = \sqrt{x}$ ($t > 0, t \ne \sqrt{5}$), ta có $t^3 - 8t - 3 = 0 \Leftrightarrow (t - 3)(t^2 + 3t + 1) = 0 \Rightarrow t = 3 \Rightarrow x = 9$.

Vậy phương trình có nghiệm duy nhất $x = 9$. $\square$

*Nhận xét:* Có thể đặt $a = x + \dfrac{5 - x}{\sqrt{x} + 1}$, $b = \dfrac{(5 - x)\sqrt{x}}{\sqrt{x} + 1}$ dẫn tới hệ $\begin{cases} a^2 b = -192 \\ a + b = 5 \end{cases} \Leftrightarrow (a, b) = (8, -3)$. Khen ngợi các bạn ở Vĩnh Phúc, Nam Định, Hà Nam, Nghệ An, Bến Tre. *(Phạm Thị Bạch Ngọc)*

---

### Bài T6/397
*Cho hai đường tròn $(O_1)$ và $(O_2)$ cắt nhau tại $K$ và $L$ sao cho $O_1, O_2$ ở cùng một nửa mặt phẳng bờ $KL$. Tiếp tuyến tại $K$ của $(O_1)$ cắt $(O_2)$ tại $A$; tiếp tuyến tại $K$ của $(O_2)$ cắt $(O_1)$ tại $B$. Tính diện tích tam giác $AKB$, biết $AL = 3$, $BL = 6$ và $\tan\widehat{AKB} = -\dfrac{1}{2}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/12-t6-hinh.svg' | relative_url }}" alt="Hình vẽ Bài T6/397">
  <figcaption>Hình vẽ Bài T6/397</figcaption>
</figure>

Từ giả thiết ta có $\widehat{AKL} = \widehat{KBL}$, $\widehat{BKL} = \widehat{LAK}$, suy ra $\triangle AKL \backsim \triangle KBL \Rightarrow KL^2 = AL\cdot BL = 18$ và

$$BK = AK\cdot\frac{BL}{KL} = AK\sqrt{2}. \quad (1)$$

Lại có $\widehat{ALK} = 180^\circ - \widehat{KAL} - \widehat{AKL} = 180^\circ - \widehat{AKL} - \widehat{BKL} = 180^\circ - \widehat{AKB}$.

Do đó $\tan\widehat{ALK} = -\tan\widehat{AKB} = \dfrac{1}{2}$, suy ra $\sin\widehat{ALK} = \sin\widehat{AKB} = \dfrac{1}{\sqrt{5}}$ (2) và $\cos\widehat{ALK} = \dfrac{2}{\sqrt{5}}$.

Áp dụng định lí côsin cho tam giác $AKL$:

$$AK^2 = AL^2 + KL^2 - 2AL\cdot KL\cdot\cos\widehat{ALK} = 9 + 18 - \frac{36\sqrt{10}}{5} = 27 - \frac{36\sqrt{10}}{5}. \quad (3)$$

Từ (1), (2), (3) suy ra

$$S_{AKB} = \frac{1}{2}AK\cdot BK\cdot\sin\widehat{AKB} = \frac{27\sqrt{10} - 72}{10} \text{ (đvdt)}. \quad \square$$

*Nhận xét:* Rất nhiều học sinh từ Hà Nội, Vĩnh Phúc, Phú Thọ, Hải Dương, Thái Bình, Nghệ An, Đà Nẵng, Quảng Nam, Phú Yên, Bình Định, Đồng Nai, Bến Tre, Long An, Tiền Giang gửi lời giải đúng và gọn. *(Hồ Quang Vinh)*

---

### Bài T7/397
*Cho $a, b, c > 0$ thỏa mãn $a + b + c = 3$. Chứng minh rằng $\sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c} + 5 \ge (a + b)(b + c)(c + a)$. Đẳng thức xảy ra khi nào?*

**Lời giải.** Áp dụng BĐT Cauchy cho bốn số dương:

$$a^3 + \sqrt[3]{a} + \sqrt[3]{a} + \sqrt[3]{a} \ge 4\sqrt[4]{a^3\big(\sqrt[3]{a}\big)^3} = 4a \iff a^3 + 3\sqrt[3]{a} \ge 4a. \quad (1)$$

Đẳng thức xảy ra khi $a = 1$. Tương tự $b^3 + 3\sqrt[3]{b} \ge 4b$ (2), $c^3 + 3\sqrt[3]{c} \ge 4c$ (3). Cộng (1), (2), (3) vế theo vế:

$$a^3 + b^3 + c^3 + 3(\sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c}) \ge 4(a + b + c) = 12. \quad (4)$$

Mặt khác $a^3 + b^3 + c^3 = (a + b + c)^3 - 3(a + b)(b + c)(c + a) = 27 - 3(a + b)(b + c)(c + a)$ (5). Thay (5) vào (4) và rút gọn ta được

$$\sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c} + 5 \ge (a + b)(b + c)(c + a).$$

Đẳng thức xảy ra khi $a = b = c = 1$. $\square$

*Nhận xét:* BĐT (1) cũng có thể chứng minh bằng khảo sát hàm $f(x) = x^3 + 3x^{1/3} - 4x$. Khen ngợi các bạn giải tốt ở Hà Nội, Vĩnh Phúc, Nghệ An, Hà Tĩnh, Bình Định, Đồng Nai, Bình Phước. *(Nguyễn Anh Dũng)*

---

### Bài T8/397
*Giải hệ phương trình $\begin{cases} x = 3z^3 + 2z^2 \\ y = 3x^3 + 2x^2 \\ z = 3y^3 + 2y^2. \end{cases}$*

**Lời giải.** Do hệ có dạng hoán vị vòng quanh nên có thể giả sử $x = \max\{x; y; z\}$. Viết lại hệ dưới dạng

$$\begin{cases} x + z = f(z) \\ y + x = f(x) \\ z + y = f(y) \end{cases} \qquad \text{với } f(t) = 3t^3 + 2t^2 + t.$$

Ta có $f'(t) = 9t^2 + 4t + 1 > 0, \forall t \in \mathbb{R}$, nên $f$ đồng biến trên $\mathbb{R}$. Khi đó $x \ge z \Leftrightarrow f(x) \ge f(z) \Leftrightarrow y + x \ge x + z \Leftrightarrow y \ge z$. Tiếp tục, $f(y) \ge f(z) \Leftrightarrow z + y \ge x + z \Leftrightarrow y \ge x$. Kết hợp $x = \max\{x; y; z\}$ suy ra $x = y$, và từ $f(y) = f(x)$ suy ra $x = z$.

Vậy $x = y = z$. Thay vào phương trình ta có $3x^3 + 2x^2 - x = 0 \Leftrightarrow x \in \left\{-1; 0; \dfrac{1}{3}\right\}$. Hệ có ba nghiệm: $(-1; -1; -1)$, $(0; 0; 0)$ và $\left(\dfrac{1}{3}; \dfrac{1}{3}; \dfrac{1}{3}\right)$. $\square$

*Nhận xét:* Cộng thêm ẩn để tạo hàm đơn điệu $f(t)$ giúp lời giải gọn hơn nhiều so với xét trực tiếp $g(t) = 3t^3 + 2t^2$. Tuyên dương các bạn giải tốt ở Bắc Ninh, Phú Thọ, Hưng Yên, Hải Dương, Thái Bình, Nam Định, Nghệ An, Hà Tĩnh, Bến Tre. *(Nguyễn Thanh Hồng)*

---

### Bài T9/397
*Cho tam giác nhọn $ABC$ có các cạnh $a, b, c$, các đường cao $h_a, h_b, h_c$, bán kính nội tiếp $r$, ngoại tiếp $R$. Chứng minh rằng*

$$\frac{9R}{a^2 + b^2 + c^2} \le \frac{1}{h_a + \sqrt{h_b h_c}} + \frac{1}{h_b + \sqrt{h_c h_a}} + \frac{1}{h_c + \sqrt{h_a h_b}} \le \frac{1}{2r}.$$

**Lời giải.** Với mọi $x, y > 0$, ta có $\dfrac{1}{x + y} \le \dfrac{1}{4}\left(\dfrac{1}{x} + \dfrac{1}{y}\right)$ và $\dfrac{1}{\sqrt{xy}} \le \dfrac{1}{2}\left(\dfrac{1}{x} + \dfrac{1}{y}\right)$, nên

$$\frac{1}{h_a + \sqrt{h_b h_c}} \le \frac{1}{4}\left(\frac{1}{h_a} + \frac{1}{\sqrt{h_b h_c}}\right) \le \frac{1}{4}\left(\frac{1}{h_a} + \frac{1}{2}\left(\frac{1}{h_b} + \frac{1}{h_c}\right)\right).$$

Viết hai bất đẳng thức tương tự rồi cộng lại, kết hợp với $\dfrac{1}{h_a} + \dfrac{1}{h_b} + \dfrac{1}{h_c} = \dfrac{1}{r}$, ta thu được

$$\frac{1}{h_a + \sqrt{h_b h_c}} + \frac{1}{h_b + \sqrt{h_c h_a}} + \frac{1}{h_c + \sqrt{h_a h_b}} \le \frac{1}{2}\left(\frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c}\right) = \frac{1}{2r}. \quad (1)$$

Mặt khác, dùng BĐT Cauchy–Schwarz $(x + y + z)\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) \ge 9$, $x + y + z \ge \sqrt{yz} + \sqrt{zx} + \sqrt{xy}$, $a^2 + b^2 + c^2 \ge bc + ca + ab$ và công thức $S = \dfrac{1}{2}a h_a = \dfrac{abc}{4R}$:

$$\sum_{\text{cyc}} \frac{1}{h_a + \sqrt{h_b h_c}} \ge \frac{9}{h_a + h_b + h_c + \sqrt{h_b h_c} + \sqrt{h_c h_a} + \sqrt{h_a h_b}} \ge \frac{9}{2(h_a + h_b + h_c)} = \frac{9}{4S\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)} = \frac{9R}{bc + ca + ab} \ge \frac{9R}{a^2 + b^2 + c^2}. \quad (2)$$

Từ (1) và (2) suy ra đpcm; dấu bằng xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

*Nhận xét:* Tuyên dương các bạn có lời giải tốt ở Bắc Ninh, Vĩnh Phúc, Nghệ An, Hà Tĩnh, Quảng Ngãi, Đồng Tháp, Đăk Lăk, Bến Tre. *(Nguyễn Minh Hà)*

---

### Bài T10/397
*Với mỗi tập $A$ gồm $n$ điểm phân biệt trong mặt phẳng ($n \ge 2$), kí hiệu $T(A)$ là tập các vectơ có điểm đầu và điểm cuối đều thuộc $A$. Xác định $\max |T(A)|$ và $\min |T(A)|$.*

**Lời giải.** *(Theo bạn Võ Văn Huy, 11A1, THPT Lê Hồng Phong, Tây Hòa, Phú Yên).*

- **Tìm $\max |T(A)|$:** Số đoạn thẳng nối hai điểm khác nhau của $A$ là $\dfrac{n(n - 1)}{2}$, do đó số vectơ khác $\vec{0}$ của $T(A)$ không quá $n(n - 1)$, suy ra $|T(A)| \le n(n - 1) + 1 = n^2 - n + 1$ (vì $\vec{0} \in T(A)$). Nếu chọn $n$ điểm thuộc một cung có số đo không quá $90^\circ$ của một đường tròn thì không có hai vectơ khác $\vec{0}$ nào bằng nhau, nên $\max |T(A)| = n^2 - n + 1$.

- **Tìm $\min |T(A)|$:** Giả sử $A_1 A_n = \max_{1 \le i, j \le n} \{A_i A_j\}$. Gọi $d$ là đường thẳng qua $A_1$ vuông góc với $A_1 A_n$ (Hình 1). Mọi điểm của $A$ đều thuộc nửa mặt phẳng bờ $d$ chứa $A_n$ và chỉ có $A_1 \in d$ (vì nếu có $A_k$ không thỏa thì $\widehat{A_k A_1 A_n} \ge 90^\circ \Rightarrow A_k A_n > A_1 A_n$, mâu thuẫn). Suy ra $2(n - 1)$ vectơ $\overrightarrow{A_1 A_2}, \dots, \overrightarrow{A_1 A_n}, \overrightarrow{A_n A_1}, \dots, \overrightarrow{A_2 A_1}$ đôi một phân biệt, nên $|T(A)| \ge 2(n - 1) + 1 = 2n - 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/12-t10-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài T10/397">
  <figcaption>Hình 1 (T10/397)</figcaption>
</figure>

Đẳng thức đạt được khi đặt $A_k$ tại điểm có tọa độ $k$ ($k = 1, 2, \dots, n$) trên trục số (Hình 2). Vậy $\min |T(A)| = 2n - 1$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/12-t10-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài T10/397">
  <figcaption>Hình 2 (T10/397)</figcaption>
</figure>

*Nhận xét:* Bài toán có ít bạn tham gia giải và duy nhất bạn Huy giải đúng. *(Đặng Hùng Thắng)*

---

### Bài T11/397
*Cho hàm số $f$ liên tục trên $\mathbb{R}$ thỏa mãn $f(2012) = 2011$ và $f(x)\cdot f_4(x) = 1, \forall x \in \mathbb{R}$ (với $f_n(x) = \underbrace{f(f\dots f(x))}_{n \text{ lần } f}$). Tính $f(2010)$.*

**Lời giải.** Do $f$ liên tục trên $\mathbb{R}$, $f(x)f_4(x) = 1$ và $f(2012) = 2011 > 0$ nên $f(x) > 0, \forall x \in \mathbb{R}$. Gọi $I(f) \subset \mathbb{R}^+$ là tập giá trị của $f$; ta có $f_4(2012) = \dfrac{1}{2011}$ và $x f_3(x) = 1 \Leftrightarrow f_3(x) = \dfrac{1}{x}$ với mọi $x \in I(f)$.

Vì $f$ liên tục trên $\mathbb{R}$ và $g(x) = \dfrac{1}{x}$ liên tục, nghịch biến trên $I(f)$ nên $f$ nghịch biến trên $I(f)$. Ta chứng minh $f(x) \equiv \dfrac{1}{x}$ trên $I(f)$. Giả sử tồn tại $x_0 \in I(f)$ sao cho $f(x_0) > \dfrac{1}{x_0}$, khi đó

$$f_2(x_0) < f\left(\frac{1}{x_0}\right) \quad (1)$$

và $\dfrac{1}{x_0} = f_3(x_0) = f(f_2(x_0)) > f_2\left(\dfrac{1}{x_0}\right)$, tức là $f\left(\dfrac{1}{x_0}\right) < f_3\left(\dfrac{1}{x_0}\right) = x_0$ (2). Từ (1) và (2) suy ra $x_0 > f_2(x_0) \Rightarrow f(x_0) < f_3(x_0) = \dfrac{1}{x_0}$, mâu thuẫn. Tương tự không tồn tại $x_0 \in I(f)$ để $f(x_0) < \dfrac{1}{x_0}$.

Vậy $f(x) = \dfrac{1}{x}$ trên $I(f)$. Do $2010 \in \left[\dfrac{1}{2011}; 2011\right] \subset I(f)$ nên $f(2010) = \dfrac{1}{2010}$. $\square$

*Nhận xét:* Đề toán quen thuộc (từng xuất hiện ở THTT 10/2008 bài T10/376 và Tuyển tập đề thi Olympic 30.4 lần VIII) nên nhiều bạn giải đúng. *(Nguyễn Văn Mậu)*

---

### Bài T12/397
*Cho dãy số $(x_n)$ xác định bởi $x_1 = 2{,}1$ và $x_{n+1} = \dfrac{x_n - 2 + \sqrt{x_n^2 + 8x_n - 4}}{2}$. Với mỗi $n \in \mathbb{N}^*$, đặt $y_n = \displaystyle\sum_{i=1}^n \dfrac{1}{x_{i+1}^2 - 4}$. Tìm $\displaystyle\lim_{n \to +\infty} y_n$.*

**Lời giải.** *(Theo bạn Vũ Huy Hoàng, 10A1, THPT Tây Thụy Anh, Thái Bình).*

Với mọi $a > 2$, ta có $\dfrac{a - 2 + \sqrt{a^2 + 8a - 4}}{2} > \dfrac{a - 2 + \sqrt{a^2 + 4a + 4}}{2} = a$, suy ra $2{,}1 = x_1 < x_2 < x_3 < \dots$ (1).

Từ hệ thức truy hồi ta có

$$(2x_{n+1} - x_n + 2)^2 = x_n^2 + 8x_n - 4 \Leftrightarrow x_{n+1}^2 - 4 = x_{n+1} x_n + 3x_n - 2x_{n+1} - 6 = (x_{n+1} + 3)(x_n - 2).$$

Do đó

$$\frac{1}{x_n - 2} = \frac{x_{n+1} + 3}{x_{n+1}^2 - 4} = \frac{x_{n+1} + 2 + 1}{x_{n+1}^2 - 4} = \frac{1}{x_{n+1} - 2} + \frac{1}{x_{n+1}^2 - 4} \Rightarrow \frac{1}{x_{n+1}^2 - 4} = \frac{1}{x_n - 2} - \frac{1}{x_{n+1} - 2}. \quad (2)$$

Từ (1) và (2) suy ra $\lim x_n = +\infty$ (vì phương trình giới hạn $x^2 - 4 = (x + 3)(x - 2)$ không có nghiệm hữu hạn $x > 2$). Khi đó

$$y_n = \sum_{i=1}^n \left(\frac{1}{x_i - 2} - \frac{1}{x_{i+1} - 2}\right) = \frac{1}{x_1 - 2} - \frac{1}{x_{n+1} - 2} = 10 - \frac{1}{x_{n+1} - 2} \xrightarrow{n \to +\infty} 10. \quad \square$$

*Nhận xét:* Ngoài bạn Hoàng, nhiều học sinh lớp 10 ở Quảng Ninh, Hà Nam, Hải Dương, Thái Bình, Nghệ An, Quảng Ngãi, Khánh Hòa, Bình Định cũng có lời giải tốt. *(Nguyễn Minh Đức)*

---

### Bài L1/397
*Một hạt khối lượng $m$ chuyển động trên mặt phẳng ngang nhẵn dưới tác dụng của lực không đổi về độ lớn $F$, phương quay trong mặt phẳng đó với vận tốc góc không đổi $\omega$. Lúc $t = 0$ hạt đứng yên. Tính:*
*a) Vận tốc của hạt theo thời gian.*
*b) Quãng đường hạt đi được giữa hai lần dừng liên tiếp và vận tốc trung bình trong thời gian đó.*

**Lời giải.**

a) Chọn hệ trục $Oxy$ gốc $O$ là vị trí ban đầu, $Ox$ cùng hướng với $\vec{F}$ lúc $t = 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/12-l1-hinh.svg' | relative_url }}" alt="Hình vẽ Bài L1/397">
  <figcaption>Hình vẽ Bài L1/397</figcaption>
</figure>

Tại thời điểm $t$, $\vec{F}$ quay được góc $\omega t$. Theo định luật II Newton $\vec{F} = m\vec{a}$:
- Theo $Ox$: $F\cos\omega t = m\dfrac{dv_x}{dt} \Rightarrow v_x = \dfrac{F}{m\omega}\sin\omega t$ (do $t = 0 \Rightarrow v_x = 0$).
- Theo $Oy$: $F\sin\omega t = m\dfrac{dv_y}{dt} \Rightarrow v_y = \dfrac{F}{m\omega}(1 - \cos\omega t)$ (do $t = 0 \Rightarrow v_y = 0$).

Độ lớn vận tốc tại thời điểm $t$:

$$v = \sqrt{v_x^2 + v_y^2} = \frac{2F}{m\omega}\left|\sin\frac{\omega t}{2}\right|.$$

b) Hạt dừng khi $\sin\dfrac{\omega t}{2} = 0 \Rightarrow t_k = k\dfrac{2\pi}{\omega}$ ($k \in \mathbb{N}$). Khoảng thời gian giữa hai lần dừng liên tiếp là $\Delta t = \dfrac{2\pi}{\omega}$.

Quãng đường đi được giữa hai lần dừng liên tiếp:

$$S = \int_0^{\frac{2\pi}{\omega}} \frac{2F}{m\omega}\sin\frac{\omega t}{2}\,dt = \frac{8F}{m\omega^2}$$

*(Lưu ý: bản in gốc ghi thiếu hệ số $2$ trong tích phân dẫn tới $\dfrac{4F}{m\omega^2}$ và $\bar{v} = \dfrac{2F}{\pi\omega m}$; khi giữ đúng $v = \dfrac{2F}{m\omega}\sin\dfrac{\omega t}{2}$ thì $S = \dfrac{8F}{m\omega^2}$ và $\bar{v} = \dfrac{4F}{\pi\omega m}$).* $\square$

*Nhận xét:* Các bạn có lời giải đúng ở Bến Tre và Hà Nam. *(Nguyễn Xuân Quang)*

---

### Bài L2/397
*Một quả cầu nhỏ bằng hợp kim chì và kẽm ở $t_1 = 140^\circ\text{C}$ được thả vào cốc chứa $m = 200\text{ g}$ nước ở $t_2 = 30^\circ\text{C}$ (hình vẽ). Khi cân bằng nhiệt, nhiệt độ là $t_3 = 31{,}8^\circ\text{C}$, quả cầu lơ lửng không chạm đáy và thể tích nước dâng thêm $V = 50\text{ cm}^3$. Tìm khối lượng chì và kẽm trong quả cầu, biết $D = 1000\text{ kg/m}^3$, $c_0 = 4{,}2\text{ kJ/kg}\cdot\text{độ}$, $c_1 = 0{,}13\text{ kJ/kg}\cdot\text{độ}$, $c_2 = 0{,}38\text{ kJ/kg}\cdot\text{độ}$. Bỏ qua trao đổi nhiệt với cốc và môi trường.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/12-l2-hinh.svg' | relative_url }}" alt="Hình vẽ Bài L2/397">
  <figcaption>Hình vẽ Bài L2/397</figcaption>
</figure>

**Lời giải.** Thể tích quả cầu $V = 50\text{ cm}^3 = 5\cdot 10^{-5}\text{ m}^3$ (bản in gốc ghi nhầm $5\cdot 10^{-6}\text{ m}^3$ nhưng tính đúng $M = 50\text{ g}$). Vì quả cầu lơ lửng trong nước nên khối lượng của nó bằng khối lượng phần nước bị chiếm chỗ: $M = V\cdot D = 50\text{ g}$.

Gọi $m_1, m_2$ (g) là khối lượng chì và kẽm. Phương trình cân bằng nhiệt $Q = Q_1 + Q_2$ cho

$$m c_0 (t_3 - t_2) = (m_1 c_1 + m_2 c_2)(t_1 - t_3) \quad \text{và} \quad m_1 + m_2 = 50.$$

Thay số ta được hệ

$$\begin{cases} 14066\,m_1 + 41116\,m_2 = 1512000 \\ m_1 + m_2 = 50 \end{cases} \Longrightarrow m_1 \approx 20\text{ g}, \quad m_2 \approx 30\text{ g}.$$

Vậy khối lượng chì là $20\text{ g}$ và khối lượng kẽm là $30\text{ g}$. $\square$

*Nhận xét:* Tuyên dương các bạn có lời giải gọn và tốt ở Thái Nguyên, Hà Nội, Hải Dương, Thái Bình, Hưng Yên, Nghệ An, Hà Tĩnh, Quảng Ngãi, Cần Thơ, Bình Định, Bến Tre. *(Nguyễn Văn Thuận)*
