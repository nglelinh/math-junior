---
layout: thtt_article
title: "Một số bất đẳng thức liên quan đến tâm đường tròn nội tiếp tam giác"
slug: "08-mot-so-bat-dang-thuc-lien-quan-den-tam-duong-tron-noi-tiep-tam-giac"
section: "Bạn đọc tìm tòi"
author: "Hoàng Minh Quân (GV THPT chuyên Nguyễn Huệ, Hà Nội)"
issue: 545
month: 11
year: 2022
magazine_pages: "35–39"
lang: vi
permalink: /thtt/545/08-mot-so-bat-dang-thuc-lien-quan-den-tam-duong-tron-noi-tiep-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/photos/sec-ban-doc.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

*Bài viết sau nhằm trình bày một số bất đẳng thức liên quan đến tâm đường tròn nội tiếp tam giác.*

**Trong bài viết này, ta sẽ sử dụng các kí hiệu sau đây:**
1. $A, B, C$ là các góc của tam giác $ABC$.
2. $a, b, c$ là các cạnh hoặc độ dài các cạnh của tam giác $ABC$.
3. $p = \dfrac{a + b + c}{2}$ là nửa chu vi của tam giác $ABC$.
4. $S$ là diện tích tam giác $ABC$.
5. $R, r$ tương ứng là bán kính (hoặc độ dài bán kính) đường tròn ngoại tiếp, nội tiếp của tam giác $ABC$.

## I. Kiến thức cơ sở

**Định lí.** *Cho $\triangle ABC$ là một tam giác bất kì có độ dài các cạnh là $BC = a, CA = b, AB = c$; $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Khi đó:*
$$IA = \frac{\sqrt{bcp(p - a)}}{p}; \qquad IB = \frac{\sqrt{cap(p - b)}}{p}; \qquad IC = \frac{\sqrt{abp(p - c)}}{p}.$$

**Chứng minh.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-08-dinh-li.svg' | relative_url }}" alt="Hình vẽ Định lí về khoảng cách từ tâm đường tròn nội tiếp I tới các đỉnh A, B, C">
</figure>

Gọi $D, E, F$ lần lượt là chân đường cao hạ từ tâm $I$ đến các cạnh $BC, CA, AB$. Ta có:
$$S = pr = \sqrt{p(p - a)(p - b)(p - c)}.$$
Suy ra $p^2 r^2 = p(p - a)(p - b)(p - c) \Leftrightarrow r^2 = \dfrac{(p - a)(p - b)(p - c)}{p}$.

Từ đó, ta có:
$$\begin{aligned}
IA^2 = IF^2 + AF^2 &= r^2 + (p - a)^2 = \frac{(p - a)(p - b)(p - c)}{p} + (p - a)^2 \\
&= \frac{p - a}{p}\left[(p - b)(p - c) + p(p - a)\right] \\
&= \frac{p - a}{4p}\left[(a + c - b)(a - c + b) + (b + c)^2 - a^2\right] = \frac{p - a}{p} bc.
\end{aligned}$$

Suy ra $IA = \dfrac{1}{p}\sqrt{bcp(p - a)}$. Tương tự: $IB = \dfrac{\sqrt{cap(p - b)}}{p}$; $IC = \dfrac{\sqrt{abp(p - c)}}{p}$.

## II. Áp dụng chứng minh bất đẳng thức

**Bài 1.** *$6r \le AI + BI + CI \le \sqrt{ab + bc + ca} \le 2(R + r) \le 3R$ $(1)$.*

**Chứng minh 1.** Áp dụng bất đẳng thức Erdős–Mordell, ta có:
$$AI + BI + CI \ge 2(ID + IE + IF) = 2 \cdot 3r = 6r.$$

**Chứng minh 2.** Sử dụng các hệ thức của Định lí, ta có:
$$IA = \sqrt{\frac{bc(p - a)}{p}}; \qquad IB = \sqrt{\frac{ca(p - b)}{p}}; \qquad IC = \sqrt{\frac{ab(p - c)}{p}}.$$

Sử dụng công thức tính diện tích tam giác $S = \dfrac{abc}{4R} = \sqrt{p(p - a)(p - b)(p - c)}$ và áp dụng bất đẳng thức Cauchy, bất đẳng thức Euler, ta có:
$$\frac{IA + IB + IC}{3} \ge \sqrt[3]{IA \cdot IB \cdot IC} = \sqrt[3]{\frac{abc}{p^2}\sqrt{p(p - a)(p - b)(p - c)}} = \sqrt[3]{\frac{abc S}{p^2}} = \sqrt[3]{\frac{4RS^2}{p^2}} = \sqrt[3]{4Rr^2} \ge \sqrt[3]{4 \cdot 2r \cdot r^2} = 2r.$$

Vậy $IA + IB + IC \ge 6r$.

Bây giờ ta chứng minh $AI + BI + CI \le \sqrt{ab + bc + ca} \le 2(R + r) \le 3R$.

Áp dụng Định lí, ta có:
$$(AI + BI + CI)^2 = \frac{1}{p^2}\left[\sqrt{bc}\sqrt{p(p - a)} + \sqrt{ca}\sqrt{p(p - b)} + \sqrt{ab}\sqrt{p(p - c)}\right]^2 \le \frac{1}{p^2}(bc + ca + ab)\left[p(p - a + p - b + p - c)\right] = bc + ca + ab.$$

Ta chứng minh $\sqrt{bc + ca + ab} \le 2(R + r)$ hay $bc + ca + ab \le 4(R + r)^2$.

Ta có $bc + ca + ab = p^2 + 4Rr + r^2$ (xem [1]). Do đó:
$$p^2 + 4Rr + r^2 \le 4R^2 + 8Rr + 4r^2 \Leftrightarrow p^2 \le 4R^2 + 4Rr + 3r^2 \quad \text{(BĐT Gerretsen)}.$$

Mặt khác, ta có $2(R + r) \le 3R \Leftrightarrow R \ge 2r$ (BĐT Euler).

Vậy $(1)$ được chứng minh. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

---

**Bài 2 *(Tạp chí Crux Bài 3033, năm 2005)*.** *Cho tam giác $ABC$ có $I$ là tâm đường tròn nội tiếp. Chứng minh rằng:*
$$6r \le IA + IB + IC \le \sqrt{12(R^2 - Rr + r^2)} \quad (2).$$

**Chứng minh.** Theo $(1)$, ta đã chứng minh $IA + IB + IC \ge 6r$. Bây giờ ta chứng minh $IA + IB + IC \le \sqrt{12(R^2 - Rr + r^2)}$.

Lại theo $(1)$, ta có $IA + IB + IC \le 2(R + r)$. Suy ra ta cần chứng minh:
$$\begin{aligned}
2(R + r) \le \sqrt{12(R^2 - Rr + r^2)} &\Leftrightarrow 4R^2 + 8Rr + 4r^2 \le 12(R^2 - Rr + r^2) \\
&\Leftrightarrow 8R^2 - 20Rr + 8r^2 \ge 0 \\
&\Leftrightarrow 4(R - 2r)(2R - r) \ge 0.
\end{aligned}$$

Bất đẳng thức cuối luôn đúng theo bất đẳng thức Euler $R \ge 2r$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

---

**Bài 3.** *$\dfrac{1}{AI} + \dfrac{1}{BI} + \dfrac{1}{CI} \ge \dfrac{9}{\sqrt{ab + bc + ca}} \ge \dfrac{9}{2(R + r)} \ge \dfrac{3}{R}$ $(3)$.*

**Chứng minh.** Áp dụng bất đẳng thức Cauchy, ta có:
$$(AI + BI + CI)\left(\frac{1}{AI} + \frac{1}{BI} + \frac{1}{CI}\right) \ge 9 \Leftrightarrow \frac{1}{AI} + \frac{1}{BI} + \frac{1}{CI} \ge \frac{9}{AI + BI + CI}.$$

Theo $(1)$, ta có $AI + BI + CI \le \sqrt{ab + bc + ca} \le 2(R + r) \le 3R$. Suy ra:
$$\frac{1}{AI} + \frac{1}{BI} + \frac{1}{CI} \ge \frac{9}{\sqrt{ab + bc + ca}} \ge \frac{9}{2(R + r)} \ge \frac{3}{R}.$$

Vậy $(3)$ được chứng minh. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

---

**Bài 4.** *$a + b + c \ge \sqrt{3}(AI + BI + CI)$ $(4)$.*

**Chứng minh.** Ta có:
$$(a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0 \Leftrightarrow (a + b + c)^2 \ge 3(ab + bc + ca) \Leftrightarrow a + b + c \ge \sqrt{3(ab + bc + ca)}.$$

Theo $(1)$, ta có $\sqrt{ab + bc + ca} \ge AI + BI + CI$. Do đó ta thu được $(4)$. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

---

**Bài 5.** *$abc \ge 3\sqrt{3}\, AI \cdot BI \cdot CI$ $(5)$.*

**Chứng minh.** Áp dụng Định lí, ta có:
$$(AI \cdot BI \cdot CI)^2 = \left(\frac{p - a}{p}bc\right)\left(\frac{p - b}{p}ac\right)\left(\frac{p - c}{p}ab\right) = \frac{(abc)^2}{p^3}(p - a)(p - b)(p - c) \le \frac{(abc)^2}{p^3}\cdot\left(\frac{p - a + p - b + p - c}{3}\right)^3 = \frac{(abc)^2}{27}.$$

Suy ra $(5)$ được chứng minh. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

---

**Bài 6.** *$8r^3 \le AI \cdot BI \cdot CI \le R^3$ $(6)$.*

**Chứng minh.** Áp dụng Định lí, ta có:
$$AI \cdot BI \cdot CI = \frac{\sqrt{p(p - a)(p - b)(p - c)}}{p^2}abc = \frac{S}{p^2}abc = \frac{pr}{p^2}abc = \frac{2abc}{a + b + c}r.$$

Mặt khác, ta có $S = \dfrac{abc}{4R} \Leftrightarrow abc = 4SR = 4prR = 2(a + b + c)rR$. Suy ra:
$$AI \cdot BI \cdot CI = \frac{2abc}{a + b + c}r = \frac{4(a + b + c)r^2 R}{a + b + c} = 4r^2 R.$$

Áp dụng bất đẳng thức Euler $R \ge 2r$, ta có $8r^3 \le 4r^2 R \le R^3$ (đpcm). Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

---

**Bài 7.** *$\dfrac{1}{IA \cdot IB} + \dfrac{1}{IB \cdot IC} + \dfrac{1}{IC \cdot IA} \le \dfrac{R + r}{2Rr^2}$ $(7)$.*

**Chứng minh.** Vẽ đường tròn ngoại tiếp $\triangle ABC$. Gọi $D, E, F$ lần lượt là giao điểm thứ hai của đường tròn với các đường phân giác trong $AI, BI, CI$; gọi $H$ là hình chiếu vuông góc của tâm $I$ lên cạnh $AB$ và $K$ là điểm đối xứng với $I$ qua $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-08-bai7.svg' | relative_url }}" alt="Hình vẽ Bài 7: đường tròn ngoại tiếp tam giác ABC và các giao điểm D, E, F">
</figure>

Ta có $\widehat{CBD} = \widehat{CAD} = \dfrac{\widehat{BAC}}{2}$, $\widehat{IBC} = \dfrac{\widehat{ABC}}{2}$. Suy ra $\widehat{CBD} + \widehat{IBC} = \dfrac{\widehat{A} + \widehat{B}}{2}$ hay $\widehat{IBD} = \dfrac{\widehat{A} + \widehat{B}}{2}$.

Mặt khác $\widehat{BID} = \dfrac{\widehat{A} + \widehat{B}}{2}$ nên tam giác $DBI$ cân ở $D$, suy ra $DB = DI$.

Xét $\triangle AIH$, ta có $\sin\dfrac{A}{2} = \dfrac{IH}{IA} = \dfrac{r}{IA}$ và $\triangle ABD$ có $\sin\dfrac{A}{2} = \dfrac{BD}{2R} = \dfrac{ID}{2R}$. Từ đó:
$$\frac{r}{IA} = \frac{ID}{2R} \Leftrightarrow IA \cdot ID = 2Rr.$$

Suy ra $IA \cdot ID = IB \cdot IE = IC \cdot IF = 2Rr$. Do đó:
$$IA + IB + IC = 2Rr\left(\frac{1}{ID} + \frac{1}{IE} + \frac{1}{IF}\right) \le 2(R + r) \quad (\text{theo kết quả } (1)).$$
Suy ra:
$$\frac{1}{ID} + \frac{1}{IE} + \frac{1}{IF} \le \frac{R + r}{Rr} \quad (*).$$

Mặt khác, do $K$ đối xứng $I$ qua $BC$ nên $KI = 2r$, $CI = CK$ và $\widehat{ICK} = \widehat{ACB}$; $\widehat{CIK} = \widehat{CKI} = \dfrac{\pi - \widehat{C}}{2} = \dfrac{\widehat{A} + \widehat{B}}{2}$.

$\triangle IBD \sim \triangle IKC$ nên $\dfrac{IB}{IK} = \dfrac{ID}{IC}$, lại có $DB = DI$; $IK = 2r$, suy ra:
$$IB \cdot IC = 2r \cdot ID \Leftrightarrow \frac{1}{IB \cdot IC} = \frac{1}{2r \cdot ID}.$$

Tương tự: $\dfrac{1}{IA \cdot IB} = \dfrac{1}{2r \cdot IF}$; $\dfrac{1}{IC \cdot IA} = \dfrac{1}{2r \cdot IE}$.

Từ $(*)$, ta có:
$$\frac{1}{IA \cdot IB} + \frac{1}{IB \cdot IC} + \frac{1}{IC \cdot IA} = \frac{1}{2r}\left(\frac{1}{ID} + \frac{1}{IE} + \frac{1}{IF}\right) \le \frac{1}{2r}\cdot\frac{R + r}{Rr} = \frac{R + r}{2Rr^2}.$$

Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

---

**Bài 8.** *$IA^2 + IB^2 + IC^2 \ge 12r^2$ $(8)$.*

**Chứng minh.** Sử dụng công thức hạ bậc và định lí côsin, ta có:
$$2\sin^2\frac{A}{2} = 1 - \cos A = 1 - \frac{b^2 + c^2 - a^2}{2bc} = \frac{a^2 - (b - c)^2}{2bc} \le \frac{a^2}{2bc}.$$

Suy ra $\sin^2\dfrac{A}{2} \le \dfrac{a^2}{4bc}$. Tương tự: $\sin^2\dfrac{B}{2} \le \dfrac{b^2}{4ac}$; $\sin^2\dfrac{C}{2} \le \dfrac{c^2}{4ab}$.

Mặt khác $\sin\dfrac{A}{2} = \dfrac{r}{IA} \Leftrightarrow \sin^2\dfrac{A}{2} = \dfrac{r^2}{IA^2} \le \dfrac{a^2}{4bc}$, suy ra $IA^2 \ge r^2\dfrac{4bc}{a^2}$.

Tương tự: $IB^2 \ge r^2\dfrac{4ac}{b^2}$, $IC^2 \ge r^2\dfrac{4ab}{c^2}$. Cộng các bất đẳng thức lại, ta được:
$$IA^2 + IB^2 + IC^2 \ge 4r^2\left(\frac{bc}{a^2} + \frac{ac}{b^2} + \frac{ab}{c^2}\right) \ge 4r^2 \cdot 3\sqrt[3]{\frac{bc}{a^2}\cdot\frac{ac}{b^2}\cdot\frac{ab}{c^2}} = 12r^2.$$

Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

---

**Bài 9.** *$\dfrac{1}{\sqrt{AI}} + \dfrac{1}{\sqrt{BI}} + \dfrac{1}{\sqrt{CI}} \le \dfrac{3}{\sqrt{2r}}$ $(9)$.*

**Chứng minh.** Áp dụng bất đẳng thức Bunyakovsky, ta có:
$$(1 + 1 + 1)\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right) \ge \left(\sqrt{\sin\frac{A}{2}} + \sqrt{\sin\frac{B}{2}} + \sqrt{\sin\frac{C}{2}}\right)^2.$$

Áp dụng bất đẳng thức $\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} \le \dfrac{3}{2}$, ta có:
$$\sqrt{\sin\frac{A}{2}} + \sqrt{\sin\frac{B}{2}} + \sqrt{\sin\frac{C}{2}} \le \sqrt{3\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right)} \le \frac{3}{\sqrt{2}}.$$

Mặt khác $\sin\dfrac{A}{2} = \dfrac{r}{IA} \Leftrightarrow \sqrt{\sin\dfrac{A}{2}} = \sqrt{\dfrac{r}{IA}}$; $\sqrt{\sin\dfrac{B}{2}} = \sqrt{\dfrac{r}{IB}}$; $\sqrt{\sin\dfrac{C}{2}} = \sqrt{\dfrac{r}{IC}}$, suy ra:
$$\sqrt{\frac{r}{IA}} + \sqrt{\frac{r}{IB}} + \sqrt{\frac{r}{IC}} \le \frac{3}{\sqrt{2}} \Leftrightarrow \frac{1}{\sqrt{AI}} + \frac{1}{\sqrt{BI}} + \frac{1}{\sqrt{CI}} \le \frac{3}{\sqrt{2r}}.$$

Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

---

**Bài 10.** *$IA^2 + IB^2 + IC^2 \ge \dfrac{1}{3}(a^2 + b^2 + c^2)$ $(10)$.*

**Chứng minh.** Ta có $\sin\dfrac{A}{2} = \dfrac{r}{IA}, \cos\dfrac{A}{2} = \dfrac{p - a}{IA}$, suy ra $\sin A = \dfrac{2r(p - a)}{IA^2}$.

Mặt khác theo định lí sin, ta có $\sin A = \dfrac{a}{2R}$. Do đó:
$$\frac{2r(p - a)}{IA^2} = \frac{a}{2R} \Leftrightarrow IA^2 = \frac{4Rr(p - a)}{a}.$$

Tương tự: $IB^2 = \dfrac{4Rr(p - b)}{b}$; $IC^2 = \dfrac{4Rr(p - c)}{c}$. Cộng các đẳng thức lại, ta được:
$$IA^2 + IB^2 + IC^2 = 4Rr\left(\frac{p - a}{a} + \frac{p - b}{b} + \frac{p - c}{c}\right) = 4Rr\left[p\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) - 3\right] = 4Rr\left[\frac{p(ab + bc + ca)}{abc} - 3\right].$$

Sử dụng hệ thức $bc + ca + ab = p^2 + 4Rr + r^2$ và công thức diện tích $S = \dfrac{abc}{4R} \Leftrightarrow abc = 4RS = 4pRr$, ta có:
$$IA^2 + IB^2 + IC^2 = 4Rr\left[\frac{p(p^2 + 4Rr + r^2)}{4Rpr} - 3\right] = p^2 - 8Rr + r^2.$$

Ta cần chứng minh $p^2 - 8Rr + r^2 \ge \dfrac{1}{3}(a^2 + b^2 + c^2)$. Sử dụng hệ thức $a^2 + b^2 + c^2 = 2(p^2 - 4Rr - r^2)$, bất đẳng thức cần chứng minh trở thành:
$$p^2 - 8Rr + r^2 \ge \frac{2}{3}(p^2 - 4Rr - r^2) \Leftrightarrow p^2 \ge 16Rr - 5r^2 \quad \text{(BĐT Gerretsen)}.$$

## 3. Bài tập tự luyện

**Bài 1 (AMM 5/2018).** Gọi $O, I, G$ và $K$ lần lượt là tâm đường tròn ngoại tiếp, nội tiếp, trọng tâm và điểm Lemoine của tam giác $ABC$. Chứng minh rằng $OG \le OI \le OK$.

**Bài 2 (Mathematical Gazette 2020).** Gọi $I$ và $I_a, I_b, I_c$ lần lượt là tâm đường tròn nội tiếp và các tâm đường tròn bàng tiếp các góc $A, B, C$ của tam giác $ABC$. Chứng minh rằng:
$$2R + 8r \le II_a + II_b + II_c \le 6R.$$

**Bài 3 (Crux tháng 2/2011).** Cho tam giác $ABC$ có $I$ là tâm đường tròn nội tiếp và $R$ là bán kính đường tròn ngoại tiếp. Chứng minh rằng:
$$\frac{3}{4} + r\left(\frac{1}{IA} + \frac{1}{IB} + \frac{1}{IC}\right) \le \frac{p^2}{12r^2}.$$

**Bài 4.** Cho tam giác $ABC$ có tâm đường tròn nội tiếp $I$. Chứng minh rằng:
$$\frac{IA^2}{a} + \frac{IB^2}{b} + \frac{IC^2}{c} \ge \frac{a^3 b^3 c^3}{(a^2 IA^2 + b^2 IB^2 + c^2 IC^2)^2}.$$

### Tài liệu tham khảo
[1] Tạ Duy Phượng – Hoàng Minh Quân, *Phương trình bậc ba với các hệ thức hình học và lượng giác trong tam giác*, NXBGD Việt Nam, 2017.
