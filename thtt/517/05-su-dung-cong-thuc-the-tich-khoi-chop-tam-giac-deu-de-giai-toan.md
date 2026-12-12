---
layout: thtt_article
title: "Sử dụng công thức thể tích khối chóp tam giác đều để giải toán"
slug: "05-su-dung-cong-thuc-the-tich-khoi-chop-tam-giac-deu-de-giai-toan"
section: "Chuẩn bị cho Kỳ thi Trung học Phổ thông Quốc gia"
author: "Nguyễn Văn Nho (GV THPT Nguyễn Duy Trinh, Nghi Lộc, Nghệ An)"
issue: 517
month: 7
year: 2020
magazine_pages: "9–11, 14"
pages: "9–11, 14"
lang: vi
permalink: /thtt/517/05-su-dung-cong-thuc-the-tich-khoi-chop-tam-giac-deu-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho Kỳ thi THPT Quốc gia">
</figure>

Bài viết giới thiệu với các bạn học sinh sắp thi THPT một số công thức bổ sung về thể tích khối chóp tam giác đều, và một số ứng dụng để giải toán tự luận và giải toán trắc nghiệm về hình học không gian.

## 1. Một số công thức bổ sung tính thể tích khối chóp đều

Xét khối chóp tam giác đều. Khi đó, nếu khối chóp đó có:

1) Cạnh đáy $a$, cạnh bên $b$ thì thể tích:
$$V = \frac{a^2\sqrt{3b^2 - a^2}}{12} \quad (1).$$

2) Cạnh đáy $a$, cạnh bên hợp với đáy một góc $\alpha$ thì thể tích:
$$V = \frac{a^3 \tan\alpha}{12} \quad (2).$$

3) Cạnh đáy $a$, mặt bên hợp với đáy một góc $\beta$ thì thể tích:
$$V = \frac{a^3 \tan\beta}{24} \quad (3).$$

4) Cạnh đáy $a$, một mặt bên có diện tích $S$ thì thể tích:
$$V = \frac{a\sqrt{48S^2 - a^4}}{24} \quad (4).$$

5) Cạnh đáy $a$, chu vi của một mặt bên là $m$ thì thể tích:
$$V = \frac{a^2\sqrt{3(m - a)^2 - 4a^2}}{24} \quad (5).$$

6) Cạnh đáy $a$, khoảng cách từ tâm của đáy đến mặt bên là $d$ thì thể tích:
$$V = \frac{a^3 d\sqrt{3}}{12\sqrt{a^2 - 12d^2}} \quad (6).$$

**Chứng minh.** Xét khối chóp tam giác đều $S.ABC$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/05-chop-tam-giac-deu.svg' | relative_url }}" alt="Khối chóp tam giác đều S.ABC">
</figure>

Gọi $O, I$ lần lượt là trọng tâm tam giác $ABC$ và trung điểm của $BC$. Khi đó $SO$ là đường cao của khối chóp.

1) Xét tam giác vuông $SAO$ có:
$$OA = \frac{a\sqrt{3}}{3},\quad SO = \sqrt{SA^2 - OA^2} = \sqrt{b^2 - \left(\frac{a\sqrt{3}}{3}\right)^2} = \frac{\sqrt{3b^2 - a^2}}{\sqrt{3}}.$$

Diện tích tam giác đều $ABC$ bằng $\frac{a^2\sqrt{3}}{4}$ nên thể tích khối chóp $S.ABC$ bằng:
$$V = \frac{1}{3} S_{ABC} \cdot SO = \frac{1}{3} \cdot \frac{a^2\sqrt{3}}{4} \cdot \frac{\sqrt{3b^2 - a^2}}{\sqrt{3}} = \frac{a^2\sqrt{3b^2 - a^2}}{12}.$$
Vậy (1) đúng.

2) Ta có góc giữa cạnh bên $SA$ và mặt phẳng đáy $(ABC)$ là góc $\widehat{SAO} = \alpha$, ta có:
$$SO = OA \tan\alpha = \frac{a\sqrt{3}\tan\alpha}{3}$$
nên thể tích khối chóp $S.ABC$:
$$V = \frac{1}{3} S_{ABC} \cdot SO = \frac{a^3 \tan\alpha}{12}.$$
Suy ra (2) đúng.

3) Ta có $SI$ và $AI$ đều vuông góc với $BC$ nên góc giữa $\text{mp}(SBC)$ và $\text{mp}(ABC)$ là góc $\widehat{SIA}$, vậy ta có góc $\widehat{SIA} = \beta$.

Xét tam giác đều $ABC$ có $OI = \frac{a\sqrt{3}}{6}$.

Xét tam giác vuông $SIO$ ta có: $SO = OI \tan\beta = \frac{a\sqrt{3}\tan\beta}{6}$.

Suy ra thể tích khối chóp $S.ABC$ là:
$$V = \frac{1}{3} S_{ABC} \cdot SO = \frac{a^3 \tan\beta}{24}.$$
Vậy (3) đúng.

4) Ta có: $S_{SBC} = \frac{1}{2} SI \cdot BC = \frac{1}{2} SI \cdot a = S \Rightarrow SI = \frac{2S}{a}$.

Xét tam giác $SIO$ có:
$$SO = \sqrt{SI^2 - OI^2} = \sqrt{\left(\frac{2S}{a}\right)^2 - \left(\frac{a\sqrt{3}}{6}\right)^2} = \frac{\sqrt{48S^2 - a^4}}{2a\sqrt{3}}.$$

Suy ra:
$$V = \frac{1}{3} S_{ABC} \cdot SO = \frac{1}{3} \cdot \frac{a^2\sqrt{3}}{4} \cdot \frac{\sqrt{48S^2 - a^4}}{2a\sqrt{3}} = \frac{a\sqrt{48S^2 - a^4}}{24}.$$
Vậy (4) đúng.

5) Gọi $x$ là độ dài của một cạnh bên, xét tam giác $SBC$ có: $x + x + a = m \Rightarrow x = \frac{m - a}{2}$. Theo công thức (1) ta được:
$$V = \frac{a^2\sqrt{3\left(\frac{m - a}{2}\right)^2 - a^2}}{12} = \frac{a^2\sqrt{3(m - a)^2 - 4a^2}}{24}.$$
Vậy (5) đúng.

6) Kẻ $OH \perp SI\; (H \in SI)$ thì khoảng cách từ $O$ đến $\text{mp}(SBC)$ bằng $OH$ nên ta có $OH = d$.

Xét tam giác vuông $SOI$, ta có:
$$\frac{1}{d^2} = \frac{1}{OI^2} + \frac{1}{OS^2} \Rightarrow \frac{1}{OS^2} = \frac{1}{d^2} - \frac{1}{\left(\frac{a\sqrt{3}}{6}\right)^2} = \frac{1}{d^2} - \frac{12}{a^2} = \frac{a^2 - 12d^2}{(ad)^2} \Rightarrow SO = \frac{ad}{\sqrt{a^2 - 12d^2}}.$$

Sử dụng công thức thể tích khối chóp ta có:
$$V = \frac{1}{3} S_{ABC} \cdot SO = \frac{1}{3} \cdot \frac{a^2\sqrt{3}}{4} \cdot \frac{ad}{\sqrt{a^2 - 12d^2}} = \frac{a^3 d\sqrt{3}}{12\sqrt{a^2 - 12d^2}}.$$
Vậy (6) đúng.

**Nhận xét.** Khối tứ diện đều cạnh $a$ là khối chóp đều tam giác có cạnh đáy và cạnh bên đều bằng $a$ nên theo (1), nó có thể tích là:
$$V = \frac{a^3\sqrt{2}}{12} \quad (7).$$

## 2. Ứng dụng

**Thí dụ 1.** *Cho khối chóp tam giác đều $S.ABC$ có cạnh đáy bằng $a$, diện tích một mặt bên bằng $\frac{5\sqrt{3}a^2}{12}$. Thể tích khối chóp $S.ABC$ bằng:*

A. $\frac{\sqrt{6}}{24}a^3$ &emsp; B. $\frac{\sqrt{6}}{12}a^3$ &emsp; C. $\frac{\sqrt{6}}{4}a^3$ &emsp; D. $\frac{\sqrt{2}}{12}a^3$.

**Hướng dẫn.** Áp dụng công thức (4) ta có:
$$V = \frac{a\sqrt{48\left(\frac{5\sqrt{3}a^2}{12}\right)^2 - a^4}}{24} = \frac{\sqrt{6}}{12}a^3 \Rightarrow \text{chọn B.}$$

**Thí dụ 2.** *Cho khối chóp tam giác đều $S.ABC$ có cạnh đáy bằng $a$, khoảng cách từ trọng tâm tam giác $ABC$ đến mặt bên $(SAB)$ bằng $\frac{a}{4}$. Thể tích khối chóp $S.ABC$ bằng:*

A. $\frac{\sqrt{3}}{24}a^3$ &emsp; B. $\frac{\sqrt{3}}{16}a^3$ &emsp; C. $\frac{\sqrt{3}}{12}a^3$ &emsp; D. $\frac{\sqrt{2}}{12}a^3$.

**Hướng dẫn.** Theo công thức (6) ta có:
$$V = \frac{a^3 \cdot \frac{a}{4} \cdot \sqrt{3}}{12\sqrt{a^2 - 12\left(\frac{a}{4}\right)^2}} = \frac{\sqrt{3}}{24}a^3 \Rightarrow \text{chọn A.}$$

**Thí dụ 3.** *Tính thể tích $V$ của khối tứ diện đều có diện tích toàn phần bằng $4\sqrt{3}$.*

A. $V = \frac{\sqrt{3}}{24}$ &emsp; B. $V = \frac{2\sqrt{2}}{3}$ &emsp; C. $V = \frac{\sqrt{2}}{12}$ &emsp; D. $V = \frac{\sqrt{2}}{4}$.

**Hướng dẫn.** Gọi cạnh của tứ diện là $x\; (x > 0)$, diện tích toàn phần của nó là:
$$S_{\text{tp}} = 4 \cdot \frac{x^2\sqrt{3}}{4} \Leftrightarrow x^2\sqrt{3} = 4\sqrt{3} \Rightarrow x = 2.$$
Theo (7) thể tích của khối tứ diện là:
$$V = \frac{2^3\sqrt{2}}{12} = \frac{2\sqrt{2}}{3} \Rightarrow \text{chọn B.}$$

**Thí dụ 4.** *Cho khối lăng trụ $ABC.A'B'C'$ có đáy là một tam giác đều cạnh $a$, và có $A'A = A'B = A'C = a\sqrt{3}$. Tính thể tích khối lăng trụ.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/05-td4-lang-tru.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4 — Lăng trụ ABC.A'B'C'">
</figure>

**Hướng dẫn.** $A'.ABC$ là hình chóp tam giác đều, có cạnh đáy $a$, cạnh bên $a\sqrt{3}$ nên theo (1) có thể tích là:
$$V_{A'.ABC} = \frac{a^2\sqrt{3(a\sqrt{3})^2 - a^2}}{12} = \frac{a^3\sqrt{2}}{6}.$$
Thể tích hình lăng trụ $ABC.A'B'C'$ bằng $3V_{A'.ABC} = \frac{a^3\sqrt{2}}{2}$.

**Thí dụ 5.** *Cho khối hộp $ABCD.A'B'C'D'$ có đáy $ABCD$ là một hình thoi cạnh $a$, có góc $\widehat{BAD} = 120^\circ$. Các đường thẳng $B'A, B'B, B'C$ đều tạo với đáy $(ABCD)$ một góc $60^\circ$. Tính thể tích khối hộp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/05-td5-hinh-hop.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5 — Khối hộp ABCD.A'B'C'D'">
</figure>

**Lời giải.**

- Vì tam giác $ABC$ có $AB = BC = a$ và góc $\widehat{ABC}$ bằng $60^\circ$ nên nó là tam giác đều cạnh $a$. Ta có $B'.ABC$ là hình chóp tam giác đều cạnh đáy $a$, góc giữa cạnh bên và mặt đáy $(ABC)$ bằng $60^\circ$ nên có thể tích (theo (2)) là:
$$V_{B'.ABC} = \frac{a^3 \tan 60^\circ}{12} = \frac{a^3\sqrt{3}}{12}.$$
- Thể tích $V$ của khối hộp bằng:
$$V = 6 V_{B'.ABC} = \frac{a^3\sqrt{3}}{2}.$$

**Thí dụ 6.** *Cho khối chóp đều $S.ABC$ có cạnh đáy $a$, cạnh bên hợp với đáy một góc $45^\circ$, gọi $M, N$ và $P$ lần lượt là trung điểm của các cạnh $BC, CA$ và $AB$. Tính thể tích của khối chóp $S.MNP$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/05-td6-chop-mnp.svg' | relative_url }}" alt="Hình vẽ Thí dụ 6 — Khối chóp S.MNP">
</figure>

**Hướng dẫn.** Ta có:
$$V_{S.MNP} = \frac{1}{4} V_{S.ABC} = \frac{1}{4} \cdot \frac{a^3 \tan 45^\circ}{12} = \frac{a^3}{48}.$$

### Bài tập

**1.** Tính thể tích khối chóp tam giác đều $S.ABC$ trong các trường hợp sau:

a) Cạnh đáy là $1$, cạnh bên là $3$.

b) Cạnh đáy là $a$, cạnh bên hợp với đáy một góc $45^\circ$.

c) Cạnh đáy là $2a$, mặt bên hợp với đáy một góc $60^\circ$.

d) Cạnh đáy là $a\sqrt{3}$, diện tích của một mặt bên là $10a^2$.

e) Cạnh đáy $a$, khoảng cách từ tâm của đáy đến một mặt bên bằng $\frac{a}{10}$.

f) Cạnh đáy $12$, chu vi của một mặt bên $30$.

**2.** Cho hình chóp tam giác đều $S.ABC$ có cạnh đáy bằng $1$, cạnh bên bằng $6$. Gọi $M, N, P, Q$ lần lượt là trọng tâm của các tam giác $ABC, SBC, SCA$ và $SAB$. Tính thể tích của khối tứ diện $MNPQ$.

**3.** Cho khối chóp tam giác đều $S.ABC$ có góc giữa cạnh bên và mặt đáy bằng $\alpha$, góc giữa mặt bên và mặt đáy bằng $\beta$. Chứng minh $\tan\beta = 2\tan\alpha$.

**4.** Cho khối chóp tam giác đều $S.ABC$ có cạnh đáy bằng $a$, góc giữa cạnh bên và mặt đáy bằng $60^\circ$. Gọi $M, N, P$ lần lượt thuộc các cạnh $SA, SB$ và $SC$ sao cho $SA = 2MA,\; NS = NB,\; PS = 3PC$. Tính thể tích khối chóp $S.MNP$.

**5.** Cho khối chóp tam giác đều $S.ABC$ có cạnh đáy là $1$, góc giữa mặt bên và mặt đáy là $45^\circ$. Gọi $M, N$ lần lượt thuộc cạnh $AB$ và $AC$ sao cho $MA = MB,\; NA = 3NC$. Tính thể tích khối chóp $S.MBCN$.
