---
layout: thtt_article
title: "Năm cách giải cho một bài toán hình học"
slug: "12-nam-cach-giai-cho-mot-bai-toan-hinh-hoc"
section: "Nhiều cách giải cho một bài toán"
author: "Phạm Bảo (32 Nguyễn Khuyến, Hà Nội)"
issue: 361
month: "07"
year: 2007
magazine_pages: "27–28"
pages: "27–28"
lang: vi
permalink: /thtt/361/12-nam-cach-giai-cho-mot-bai-toan-hinh-hoc/
---

Trong chương trình hình học Trung học cơ sở có định lí: *"Trong một tam giác cân, đường phân giác của hai góc đáy bằng nhau"*. Chứng minh định lí này quá dễ. Tuy nhiên định lí đảo: *"Nếu một tam giác có hai đường phân giác trong bằng nhau thì tam giác đó cân"* thì không phải vậy. Hơn nữa nếu đào sâu suy nghĩ vẫn có thể phát hiện ra nhiều cách chứng minh cho định lí đảo này.

### Cách thứ nhất

Tam giác $ABC$ có hai đường phân giác trong $BE$ và $CD$ bằng nhau, $\widehat{B_1} = \widehat{B_2}$; $\widehat{C_1} = \widehat{C_2}$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/nam-cach-hinh-1.svg' | relative_url }}" alt="Hình 1 — Dựng hình bình hành BDFE">
  <figcaption>Hình 1</figcaption>
</figure>

Từ $D$ kẻ $DF$ song song và bằng $BE$, ta có $\triangle CDF$ cân ($CD = DF$) nên $\widehat{DFC} = \widehat{DCF}$ ($\widehat{F_2} + \widehat{F_1} = \widehat{C_1} + \widehat{C_3}$). Tứ giác $BDFE$ là hình bình hành nên $\widehat{B_2} = \widehat{F_2}$, $BD = EF$.

Giả sử $\widehat{B_2} \neq \widehat{C_2}$, không giảm tổng quát ta coi $\widehat{B_2} > \widehat{C_2}$ thì $\widehat{F_2} > \widehat{C_2} \implies \widehat{F_1} < \widehat{C_3}$, lúc đó $EF > CE$ hay $BD > CE$.

$\triangle BDC$ và $\triangle BEC$ có cạnh $BC$ chung, $DC = BE$, $BD > CE$ nên $\widehat{C_1} > \widehat{B_1}$, mâu thuẫn với $\widehat{B_2} > \widehat{C_2}$. Vậy $\widehat{B_2} = \widehat{C_2}$ nên $\widehat{B} = \widehat{C}$, tức là $\triangle ABC$ cân. $\square$

### Cách thứ hai

Xét $\triangle BDC$ và $\triangle BEC$ có $BC$ chung; $CD = BE$. So sánh cạnh $BD$ và $CE$. Đặt $BC = a; \, CA = b; \, AB = c$ (h. 1). Theo tính chất đường phân giác trong:

$$\frac{BD}{DA} = \frac{a}{b} \implies \frac{BD}{DA + BD} = \frac{a}{a + b} \implies BD = \frac{ac}{a + b}.$$

Tương tự $CE = \dfrac{ab}{a + c}$. Nếu $BD > CE$ thì

$$\frac{ac}{a + b} > \frac{ab}{a + c} \implies c(a + c) > b(a + b) \iff a(c - b) + c^2 - b^2 > 0 \implies (c - b)(a + b + c) > 0 \implies c > b.$$

Tương tự nếu $BD < CE$ thì $c < b$. Do đó $BD = CE \iff c = b$. Vậy $\triangle ABC$ cân.

### Cách thứ ba

Tạo hai tam giác $MDC$ và $NBE$ có diện tích bằng diện tích tam giác $ABC$ bằng cách trên cạnh $BC$ kéo dài về phía $B$ lấy đoạn $BM = b$, về phía $C$ lấy đoạn $CN = c$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/nam-cach-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tạo hai tam giác MDC và NBE">
  <figcaption>Hình 2</figcaption>
</figure>

Khi đó $D$ cách đều hai cạnh $BC$ và $AC$ nên $S_{ADC} = S_{DMB}$. Từ đó suy ra $S_{DMC} = S_{ABC}$, tương tự $S_{EBN} = S_{ABC}$, do đó $S_{DMC} = S_{EBN}$. Vì $S_{DMC} = \dfrac{1}{2} CD \cdot MH$, $S_{EBN} = \dfrac{1}{2} BE \cdot NK$ và $CD = BE$ nên $MH = NK$.

Mặt khác $MH = (a+b)\sin\dfrac{C}{2}$; $NK = (a+c)\sin\dfrac{B}{2}$. Suy ra $(a+b)\sin\dfrac{C}{2} = (a+c)\sin\dfrac{B}{2}$, nên

$$a\left(\sin\frac{C}{2} - \sin\frac{B}{2}\right) + b\sin\frac{C}{2} - c\sin\frac{B}{2} = 0 \qquad (1)$$

Thay $b = 2R\sin B = 4R\sin\dfrac{B}{2}\cos\dfrac{B}{2}$, $c = 2R\sin C = 4R\sin\dfrac{C}{2}\cos\dfrac{C}{2}$ vào (1) ta có

$$a\left(\sin\frac{C}{2} - \sin\frac{B}{2}\right) + 4R\sin\frac{B}{2}\sin\frac{C}{2}\left(\cos\frac{B}{2} - \cos\frac{C}{2}\right) = 0.$$

Vì $4R\sin\dfrac{B}{2}\sin\dfrac{C}{2} > 0$, còn $\left(\sin\dfrac{C}{2} - \sin\dfrac{B}{2}\right)$ và $\left(\cos\dfrac{B}{2} - \cos\dfrac{C}{2}\right)$ là hai đại lượng cùng dấu nên đẳng thức trên chỉ đúng khi $\dfrac{B}{2} = \dfrac{C}{2}$, tức là $\triangle ABC$ cân. $\square$

### Cách thứ tư

Gọi $O$ là giao của $BE$ và $CD$, tức $O$ là tâm đường tròn nội tiếp $\triangle ABC$. $P, Q, R$ lần lượt là hình chiếu của $O$ trên $BC, CA, AB$. Ta có $BP = BR; \, CP = CQ; \, AQ = AR$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/nam-cach-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tâm nội tiếp O và hình chiếu P, Q, R">
  <figcaption>Hình 3</figcaption>
</figure>

Mặt khác

$$PM = PB + BM = PB + CQ + QA, \qquad PN = PC + CN = PC + BR + AR.$$

Do đó $PM = PN$, $OP \perp MN$, $\triangle MON$ cân, $OM = ON$, $\widehat{M_1} = \widehat{N_1}$, $\triangle MHO = \triangle NOK$ (vì $OM = ON$; $MH = NK$ theo chứng minh ở cách trên). Suy ra $\widehat{HOM} = \widehat{KON}$, mà $\widehat{HOM} = \widehat{C_1} + \widehat{M_1}$ và $\widehat{KON} = \widehat{B_1} + \widehat{N_1}$, nên $\widehat{C_1} = \widehat{B_1}$. Vậy $\triangle ABC$ cân. $\square$

### Cách thứ năm

Dùng công thức tính diện tích tam giác: $S_{ABC} = \dfrac{1}{2} ab\sin C$, $S_{ACD} = \dfrac{1}{2} b \cdot CD \sin\dfrac{C}{2}$, $S_{BCD} = \dfrac{1}{2} a \cdot CD \sin\dfrac{C}{2}$, ta tính được

$$CD = \frac{2ab\cos\dfrac{C}{2}}{a + b}, \qquad \text{tương tự } BE = \frac{2ac\cos\dfrac{B}{2}}{a + c}.$$

Nên $BE = CD \iff \dfrac{2ac\cos\frac{B}{2}}{a + c} = \dfrac{2ab\cos\frac{C}{2}}{a + b} \iff c(a+b)\cos\dfrac{B}{2} - b(a+c)\cos\dfrac{C}{2} = 0$

$$\iff bc\left(\cos\frac{B}{2} - \cos\frac{C}{2}\right) + a\left(c\cos\frac{B}{2} - b\cos\frac{C}{2}\right) = 0$$

$$\iff bc\left(\cos\frac{B}{2} - \cos\frac{C}{2}\right) + 2aR\cos\frac{B}{2}\cos\frac{C}{2}\left(\sin\frac{C}{2} - \sin\frac{B}{2}\right) = 0.$$

Lập luận tương tự như cách thứ ba ta có $\dfrac{B}{2} = \dfrac{C}{2}$ và do vậy $\triangle ABC$ cân.

*Nhận xét.* Trong năm cách giải trên, ngoài việc sử dụng chung giả thiết $BE = CD$ thì cách thứ nhất sử dụng định nghĩa phân giác; cách thứ hai sử dụng tính chất đường phân giác chia cạnh đối diện tỉ lệ với cạnh bên; cách thứ ba sử dụng tính chất cách đều hai cạnh để tạo các tam giác đồng diện tích; cách thứ tư khai thác triệt để tâm đường tròn nội tiếp $O$; cách thứ năm sử dụng công thức diện tích tam giác. Từ một giả thiết đơn giản ta có nhiều hướng khai thác phong phú để sáng tạo nhiều cách giải khác nhau.
