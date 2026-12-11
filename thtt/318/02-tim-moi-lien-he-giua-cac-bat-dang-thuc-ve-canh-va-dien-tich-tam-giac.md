---
layout: thtt_article
title: "Tìm mối liên hệ giữa các bất đẳng thức về cạnh và diện tích tam giác"
slug: "02-tim-moi-lien-he-giua-cac-bat-dang-thuc-ve-canh-va-dien-tich-tam-giac"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Việt Hải"
issue: 318
month: "12"
year: 2003
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/318/02-tim-moi-lien-he-giua-cac-bat-dang-thuc-ve-canh-va-dien-tich-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong khi học toán việc tìm tòi để tìm mối liên hệ giữa các hệ thức, bất đẳng thức rất cần thiết và thú vị, nó giúp ta củng cố kiến thức đã có, hệ thống hóa chúng, cho phép ghi nhớ sâu sắc để vận dụng vào giải toán, đồng thời tập cho ta làm quen với việc nghiên cứu toán học. Trong bài này ta thử tìm tòi về mối liên hệ giữa các cạnh và diện tích tam giác.

Cho tam giác $ABC$ với $BC = a$, $CA = b$, $AB = c$ và $a + b + c = 2p$. Xuất phát từ công thức $2S = a \cdot AH$, trong đó $S, AH$ lần lượt là diện tích và đường cao của $\triangle ABC$, ta tìm các bất đẳng thức (BĐT) liên hệ giữa diện tích và các cạnh của tam giác.

Từ $2S = a \cdot AH$ suy ra $2S \le ab$ và $2S \le ac$. Tương tự có $2S \le bc$. Cộng theo từng vế ba bất đẳng thức trên và chú ý rằng dấu đẳng thức không xảy ra đồng thời nên có
$$6S < ab + bc + ca \Rightarrow S < \frac{1}{6}(ab + bc + ca) \qquad (1)$$
Từ đó, áp dụng BĐT $ab + bc + ca \le a^2 + b^2 + c^2$ $(*)$ có
$$S < \frac{1}{6}(a^2 + b^2 + c^2) \qquad (2)$$

Sự ước lượng trên của $S$ theo $a, b, c$ chưa thật tốt nên ta tìm cách khác dựa vào công thức Hê-rông.

Giả sử $\widehat{BAC}$ là góc lớn nhất của $\triangle ABC$ thì các góc $\widehat{ABC}$ và $\widehat{ACB}$ đều nhọn nên chân của đường cao $AH$ nằm trong đoạn $BC$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC với đường cao AH">
  <figcaption>Hình 1</figcaption>
</figure>

Áp dụng định lí Pi-ta-go (có thể $BH = 0$ hoặc $CH = 0$):
$$4S^2 = a^2 \cdot AH^2 = a^2(b^2 - CH^2) = a^2 b^2 - a^2 CH^2.$$
Mặt khác $BH^2 = AB^2 - AH^2 = AB^2 - (AC^2 - CH^2) = AB^2 - AC^2 + CH^2$, và
$$BH^2 = (BC - CH)^2 = BC^2 + CH^2 - 2BC \cdot CH.$$
Từ hai đẳng thức trên đối với $BH^2$ suy ra $c^2 - b^2 = a^2 - 2a \cdot CH$ hay $4a^2 \cdot CH^2 = (a^2 + b^2 - c^2)^2$, thay vào hệ thức tính $S$ được:
$$16S^2 = 4a^2 b^2 - (a^2 + b^2 - c^2)^2 \qquad (3)$$
hay $S = \dfrac{1}{4}\sqrt{4a^2 b^2 - (a^2 + b^2 - c^2)^2}$.

Từ $(3)$ có
$$\begin{aligned}
16S^2 &= (2ab + a^2 + b^2 - c^2)(2ab - a^2 - b^2 + c^2) \\
&= \bigl((a+b)^2 - c^2\bigr)\bigl(c^2 - (a-b)^2\bigr) \qquad (3') \\
&= (a+b+c)(a+b-c)(c+a-b)(c-a+b) \\
&= 2p \cdot 2(p-c) \cdot 2(p-b) \cdot 2(p-a).
\end{aligned}$$
Ta có công thức Hê-rông
$$S^2 = p(p-a)(p-b)(p-c)$$
hay
$$S = \sqrt{p(p-a)(p-b)(p-c)} \qquad (4)$$

Chú ý rằng các công thức $(3)$ và $(4)$ là tương đương. Từ công thức Hê-rông có nhiều cách tìm BĐT giữa $S$ và $a, b, c$.

**Cách 1.** Áp dụng BĐT Cô-si cho $3$ số được:
$$(p-a)(p-b)(p-c) \le \left(\frac{p-a+p-b+p-c}{3}\right)^3 \Leftrightarrow p(p-a)(p-b)(p-c) \le \frac{p^4}{27}.$$
Áp dụng công thức Hê-rông ta có
$$S^2 \le \frac{p^4}{27} \Leftrightarrow S \le \frac{\sqrt{3}}{9} p^2 \Leftrightarrow 12\sqrt{3} S \le (a+b+c)^2 \text{ hay } S \le \frac{\sqrt{3}}{36}(a+b+c)^2 \qquad (5)$$
Đẳng thức xảy ra $\Leftrightarrow \triangle ABC$ đều.

Khai triển vế phải của $(5)$ rồi áp dụng BĐT $(*)$ có $(a+b+c)^2 \le 3(a^2 + b^2 + c^2)$ nên
$$4\sqrt{3} S \le a^2 + b^2 + c^2 \text{ hay } S \le \frac{\sqrt{3}}{12}(a^2 + b^2 + c^2) \qquad (6)$$
Đẳng thức xảy ra $\Leftrightarrow \triangle ABC$ đều.

**Cách 2.** Biến đổi công thức $(3')$ được
$$\begin{aligned}
16S^2 &= \bigl((a+b)^2 - c^2\bigr)\bigl(c^2 - (a-b)^2\bigr) \\
&= (a+b)^2 c^2 - c^4 + (a-b)^2 c^2 - (a^2 - b^2)^2 \\
\Rightarrow 16S^2 &= 2(a^2 b^2 + b^2 c^2 + c^2 a^2) - (a^4 + b^4 + c^4) \qquad (7)
\end{aligned}$$
Từ BĐT $(*)$ có $a^2 b^2 + b^2 c^2 + c^2 a^2 \le a^4 + b^4 + c^4$ $(**)$ nên từ $(7)$ có
$$16S^2 \le a^2 b^2 + b^2 c^2 + c^2 a^2 \text{ hay } S \le \frac{1}{4}\sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2} \qquad (8)$$
Từ $(8)$ và $(**)$ suy ra $16S^2 \le a^4 + b^4 + c^4$ hay
$$S \le \frac{1}{4}\sqrt{a^4 + b^4 + c^4} \qquad (9)$$

**Cách 3.** Từ BĐT $(*)$ có
$$(xy)(yz) + (yz)(zx) + (zx)(xy) \le (xy)^2 + (yz)^2 + (zx)^2 \Leftrightarrow 3xyz(x+y+z) \le (xy+yz+zx)^2.$$
Đặt $x = p - a$, $y = p - b$, $z = p - c$ thì $x + y + z = p$, từ công thức Hê-rông và BĐT trên có:
$$4\sqrt{3} S = 4\sqrt{3xyz(x+y+z)} \le 4(xy + yz + zx)$$
mà
$$\begin{aligned}
4(xy + yz + zx) &= (2p-2a)(2p-2b) + (2p-2b)(2p-2c) + (2p-2c)(2p-2a) \\
&= (b+c-a)(a+c-b) + (a+c-b)(a+b-c) + (a+b-c)(b+c-a) \\
&= c^2 - (a-b)^2 + a^2 - (b-c)^2 + b^2 - (c-a)^2.
\end{aligned}$$
Từ đó suy ra:
$$4\sqrt{3} S + (a-b)^2 + (b-c)^2 + (c-a)^2 \le a^2 + b^2 + c^2 \qquad (10)$$
và
$$4\sqrt{3} S \le 2(ab + bc + ca) - (a^2 + b^2 + c^2) \qquad (11)$$
Áp dụng BĐT $(*)$ vào $(11)$ dẫn đến
$$4\sqrt{3} S \le ab + bc + ca \text{ hay } S \le \frac{\sqrt{3}}{12}(ab + bc + ca) \qquad (12)$$
Đẳng thức xảy ra khi và chỉ khi $xy = yz = zx \Leftrightarrow x = y = z \Leftrightarrow a = b = c \Leftrightarrow \triangle ABC$ là đều.

Nếu áp dụng BĐT $(*)$ thì từ $(12)$ suy ra công thức $(5)$, $(6)$ và $(8)$. Cũng dễ thấy từ $(12)$ suy ra $(1)$ và từ $(6)$ suy ra $(2)$. Từ $(10)$ suy ra $(6)$.

Áp dụng BĐT $(**)$ thì từ công thức $(8)$ suy ra $(6)$ và từ $(6)$ suy ra $(9)$.

Ta có thể tóm tắt mối liên hệ giữa các bất đẳng thức về mối liên hệ giữa diện tích và các cạnh của một tam giác trong sơ đồ sau, trong đó vế phải của công thức $(12)$ là sự ước lượng tốt nhất của $S$ theo $a, b, c$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/figures/thcs-so-do-bdt.svg' | relative_url }}" alt="Sơ đồ mối liên hệ giữa các bất đẳng thức về cạnh và diện tích tam giác">
  <figcaption>Sơ đồ mối liên hệ giữa các bất đẳng thức (1), (2), (5), (6), (8), (9), (12)</figcaption>
</figure>
