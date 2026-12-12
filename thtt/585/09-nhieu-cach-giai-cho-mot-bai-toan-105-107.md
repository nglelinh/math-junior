---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 105 – Đề bài toán 107)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-105-107"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Quang Nam – Khánh Bình – La Đại Cương"
issue: 585
month: 3
year: 2026
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/585/nhieu-cach-giai-cho-mot-bai-toan-105-107/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/photos/banner-nhieucachgiai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>
## Giải bài toán 105

**BÀI TOÁN 105.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang cân, $$AB = BC = CD = 2$$, $$AD = 4$$, cạnh bên $$SA = 2\sqrt{6}$$ và vuông góc với mặt phẳng $(ABCD)$. Tính côsin góc phẳng nhị diện $$[B, SC, D]$$.*

**Lời giải.**

### 1) Chứng minh góc phẳng nhị diện $$[B, SC, D]$$ là góc tù

Đặt $$[B, SC, D] = \alpha$$. Dễ thấy hình thang $ABCD$ là nửa lục giác đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art09-fig01.svg' | relative_url }}" alt="Hình vẽ Bài toán 105 — Cách 1 dựng hình chữ nhật SADK">
</figure>

*Cách 1.* Ta có $$\begin{cases} CD \perp AC \\ CD \perp SA \end{cases} \Rightarrow CD \perp (SAC) \Rightarrow (SCD) \perp (SAC)$$ $(1)$.

Hai điểm $$B$$ và $$D$$ khác phía so với đường thẳng $$AC$$ nên $$B$$ và $$D$$ khác phía so với mặt phẳng $$(SAC)$$ $(2)$. Từ $(1)$ và $(2)$ suy ra góc phẳng nhị diện $$[B, SC, D]$$ là góc tù và $$\alpha = 90^\circ + \beta$$ (với $$\beta = [B, SC, A]$$ nhọn).

*Cách 2.* Dựng $$K$$ là đỉnh thứ tư của hình chữ nhật $SADK$, $$H$$ là hình chiếu vuông góc của $$D$$ lên $$BC$$ ($$\widehat{BCD} = 120^\circ$$, nên $$H$$ nằm ngoài cạnh $$BC$$). Ta có $$AD \perp (DHK)$$, mà $$BC \parallel AD \Rightarrow BC \perp (DHK)$$.

Gọi $$I$$ là hình chiếu vuông góc của $$D$$ lên $$HK$$, suy ra $$I$$ là hình chiếu của $$D$$ lên $$(SBC)$$. Vì $$\triangle DHK$$ vuông tại $$D$$, $$I$$ thuộc đoạn $$HK$$; trong mặt phẳng $(SBCK)$, hai điểm $$B$$ và $$I$$ nằm khác phía so với đường thẳng $$SC$$, nên góc phẳng nhị diện $$[B, SC, D]$$ là góc tù.

### 2) Tính số đo góc $$\alpha$$

*Cách 1.* Ta có $$\cos\alpha = \cos(\beta + 90^\circ) = -\sin\beta$$. Gọi $$J$$ là hình chiếu của $$A$$ lên $$SC$$. Ta có $$AC = \sqrt{AD^2 - CD^2} = 2\sqrt{3}$$ và:

$$\frac{1}{AJ^2} = \frac{1}{AS^2} + \frac{1}{AC^2} = \frac{1}{24} + \frac{1}{12} = \frac{1}{8} \Rightarrow AJ = 2\sqrt{2}.$$

Mặt khác $$d(A, (SBC)) = d(D, (SBC)) = DI$$, với $$HD = \sqrt{3}$$ ($$\triangle HCD$$ là nửa tam giác đều), do đó:

$$\frac{1}{DI^2} = \frac{1}{DK^2} + \frac{1}{DH^2} = \frac{1}{24} + \frac{1}{3} = \frac{3}{8} \Rightarrow DI = \frac{2\sqrt{6}}{3}.$$

Vậy $$\sin\beta = \dfrac{d(A, (SBC))}{AJ} = \dfrac{1}{\sqrt{3}} \Rightarrow \cos\alpha = -\dfrac{1}{\sqrt{3}}$$.

*Cách 2.* Gọi $$P$$ là hình chiếu của $$B$$ lên $$AC$$, $$Q$$ là hình chiếu của $$B$$ lên $$SC$$. Khi đó $$SC \perp (BPQ)$$, $$\triangle BPQ$$ vuông tại $$P$$ và $$\beta = \widehat{BQP}$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art09-fig02.svg' | relative_url }}" alt="Hình vẽ Bài toán 105 — Cách 2 hình chiếu P, Q">
</figure>

Ta có $$SC = \sqrt{SA^2 + AC^2} = 6$$, $$SB = \sqrt{SA^2 + AB^2} = 2\sqrt{7}$$, $$S_{\triangle ABC} = \dfrac{1}{2}BA \cdot BC \sin 120^\circ = \sqrt{3} \Rightarrow BP = \dfrac{2S_{\triangle ABC}}{AC} = 1$$.

Lại có $$\cos\widehat{BCS} = \dfrac{SC^2 + BC^2 - SB^2}{2 \cdot SC \cdot BC} = \dfrac{1}{2} \Rightarrow \widehat{BCS} = 60^\circ$$. Suy ra $$S_{\triangle SBC} = \dfrac{1}{2}SC \cdot BC \sin 60^\circ = 3\sqrt{3} \Rightarrow BQ = \dfrac{2S_{\triangle SBC}}{SC} = \sqrt{3}$$.

Vậy $$\sin\beta = \dfrac{BP}{BQ} = \dfrac{1}{\sqrt{3}} \Rightarrow \cos\alpha = -\dfrac{1}{\sqrt{3}}$$.

*Cách 3 (công thức tính nhanh thể tích cho $$V_{S.BCD}$$).* Ta có $$S_{\triangle SCD} = \dfrac{1}{2}SC \cdot CD = 6$$, $$V_{S.BCD} = \dfrac{1}{3}SA \cdot S_{\triangle BCD} = 2\sqrt{2}$$. Mặt khác:

$$V_{S.BCD} = \frac{2 S_{\triangle SBC} \cdot S_{\triangle SCD} \cdot \sin\alpha}{3 \cdot SC} = 2\sqrt{3}\sin\alpha \Rightarrow \sin\alpha = \sqrt{\frac{2}{3}} \Rightarrow \cos\alpha = -\frac{1}{\sqrt{3}}.$$

*Cách 4 (công thức tính nhanh thể tích cho $$V_{S.ABC}$$).*

$$V_{S.ABC} = \frac{2 S_{\triangle SBC} \cdot S_{\triangle SAC} \cdot \sin\beta}{3 \cdot SC} = 2\sqrt{6}\sin\beta = 2\sqrt{2} \Rightarrow \sin\beta = \frac{1}{\sqrt{3}} \Rightarrow \cos\alpha = -\frac{1}{\sqrt{3}}.$$

*Cách 5 (phương pháp tọa độ hóa).* Chọn hệ trục tọa độ như hình vẽ với $$A(0; 0; 0)$$, $$B(\sqrt{3}; 1; 0)$$, $$C(\sqrt{3}; 3; 0)$$, $$D(0; 4; 0)$$, $$S(0; 0; 2\sqrt{6})$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art09-fig03.svg' | relative_url }}" alt="Hình vẽ Bài toán 105 — Cách 5 tọa độ hóa Oxyz">
</figure>

Khi đó $$\overrightarrow{SB} = (\sqrt{3}; 1; -2\sqrt{6})$$, $$\overrightarrow{BC} = (0; 2; 0) \Rightarrow [\overrightarrow{SB}, \overrightarrow{BC}] = (4\sqrt{6}; 0; 2\sqrt{3})$$, chọn $$\vec{n}_1 = (2\sqrt{2}; 0; 1)$$ là vectơ pháp tuyến của $$(SBC)$$.

Tương tự $$\overrightarrow{SC} = (\sqrt{3}; 3; -2\sqrt{6})$$, $$\overrightarrow{SD} = (0; 4; -2\sqrt{6}) \Rightarrow [\overrightarrow{SC}, \overrightarrow{SD}] = (2\sqrt{6}; 6\sqrt{2}; 4\sqrt{3})$$, chọn $$\vec{n}_2 = (\sqrt{6}; 3\sqrt{2}; 2\sqrt{3})$$ là vectơ pháp tuyến của $$(SCD)$$. Suy ra:

$$\cos\alpha = -\frac{\lvert \vec{n}_1 \cdot \vec{n}_2 \rvert}{\lvert \vec{n}_1 \rvert \cdot \lvert \vec{n}_2 \rvert} = -\frac{6\sqrt{3}}{3 \cdot 6} = -\frac{\sqrt{3}}{3}.$$

*Nguyễn Quang Nam (GV Trường THPT Quỳ Hợp 2, Nghệ An)*

*Nhận xét:* Hoan nghênh bạn Nguyễn Hoàng Anh (11A1, TH, THCS&THPT Lê Thánh Tông, TP. Hồ Chí Minh) đã đóng góp một cách giải khác cho chuyên mục này. — **Khánh Bình (Hà Nội)**

---

## Đề bài toán 107

**BÀI TOÁN 107.** *Cho tam giác $$ABC$$ vuông tại $$A$$ có $$\widehat{B} = 60^\circ$$. Gọi $$M$$ là trung điểm của cạnh $$BC$$. Trên các cạnh $$AB, AC$$ lần lượt lấy các điểm $$P, Q$$. Chứng minh rằng $$\widehat{PMQ} = 90^\circ$$ khi và chỉ khi $$BP + \sqrt{3}\,CQ = BC$$.*

*(Ví dụ 4, trang 69, tập 1, SGK Toán 10 – Kết nối tri thức với cuộc sống).* — **La Đại Cương (GV THPT Cam Lộ, Quảng Trị)**
