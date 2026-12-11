---
layout: thtt_article
title: "Tính khoảng cách nhờ tính chất của tứ diện vuông"
slug: "04-tinh-khoang-cach-nho-tinh-chat-cua-tu-dien-vuong"
section: "Chuẩn bị thi vào đại học"
author: "Hoàng Đức Nguyên (GV khối THPT chuyên ĐHSP Hà Nội)"
issue: 384
month: "06"
year: 2009
magazine_pages: "4–5, 31"
pages: "4–5, 31"
lang: vi
permalink: /thtt/384/04-tinh-khoang-cach-nho-tinh-chat-cua-tu-dien-vuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/photos/header-chuan-bi-dh.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

**Định nghĩa.** *Tứ diện vuông là tứ diện có một góc tam diện ba mặt vuông.*

Trong tứ diện vuông có một tính chất đáng chú ý sau đây.

**Tính chất.** *Giả sử $O.ABC$ là tứ diện vuông ($OA \perp OB, OB \perp OC, OC \perp OA$). Khi đó đường cao $OH$ của tứ diện $O.ABC$ được tính theo công thức*

$$\frac{1}{OH^2} = \frac{1}{OA^2} + \frac{1}{OB^2} + \frac{1}{OC^2}.$$

Sử dụng tính chất này để tính khoảng cách từ một điểm đến một mặt phẳng trong nhiều trường hợp tỏ ra khá thuận lợi. Sau đây là một số thí dụ, như là sự tiếp nối của bài *"Tính khoảng cách từ một điểm đến một mặt phẳng và khoảng cách giữa hai đường thẳng chéo nhau"* (THTT số 367, 1/2008). Trong bài viết, kí hiệu $d(a; b)$ là khoảng cách giữa đường thẳng $a$ và đường thẳng $b$; $d(X; (YZT))$ là khoảng cách từ điểm $X$ đến mặt phẳng $(YZT)$.

### Thí dụ 1

*Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thoi tâm $O$, cạnh $a$, $\widehat{BAD} = 60^\circ$, $SO \perp (ABCD)$ và $SO = \dfrac{3a}{4}$.*
*a) Tính $d(O; (SBC))$, $d(A; (SBC))$.*
*b) Tính $d(AD; SB)$.*

**Lời giải.** *(Bạn đọc tự vẽ hình).*
a) Từ giả thiết ta tính được $OB = \dfrac{a}{2}$; $OC = \dfrac{a\sqrt{3}}{2}$. Do tứ diện $O.SBC$ vuông tại $O$ nên

$$\frac{1}{d^2(O; (SBC))} = \frac{1}{OS^2} + \frac{1}{OB^2} + \frac{1}{OC^2} = \frac{16}{9a^2} + \frac{4}{a^2} + \frac{4}{3a^2} = \frac{64}{9a^2}.$$

Suy ra $d(O; (SBC)) = \dfrac{3a}{8}$. Lại có $\dfrac{d(A; (SBC))}{d(O; (SBC))} = \dfrac{CA}{CO} = 2$, nên $d(A; (SBC)) = 2d(O; (SBC)) = 2\cdot\dfrac{3a}{8} = \dfrac{3a}{4}$.

b) Vì $AD \parallel (SBC)$ nên $d(AD; SB) = d(AD; (SBC)) = d(A; (SBC)) = \dfrac{3a}{4}$. $\square$

### Thí dụ 2

*Cho hình lập phương $ABCD.A'B'C'D'$ có cạnh bằng $a$. Tính $d(AC; DC')$.*

**Lời giải** (Hình 1). Vì $AC \parallel (DA'C')$ nên

$$d(AC; DC') = d(AC; (DA'C')) = d(A; (DA'C')) = d(D'; (DA'C')).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/04-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hình lập phương ABCD.A'B'C'D'">
  <figcaption>Hình 1</figcaption>
</figure>

Tứ diện $D'.DA'C'$ vuông tại $D'$ nên

$$\frac{1}{d^2(D'; (DA'C'))} = \frac{1}{D'A'^2} + \frac{1}{D'C'^2} + \frac{1}{D'D^2} = \frac{3}{a^2}.$$

Do đó $d(AC; DC') = \dfrac{a\sqrt{3}}{3}$. $\square$

### Thí dụ 3 (Đề thi TSĐH khối D năm 2008)

*Cho lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ là tam giác vuông tại $B$, $AB = BC = a$, cạnh bên $AA' = a\sqrt{2}$. Gọi $M$ là trung điểm của $BC$. Tính $d(AM; B'C)$.*

**Lời giải** (Hình 2). Gọi $E$ là trung điểm của $BB'$, suy ra $B'C \parallel (AME)$. Do đó

$$d(AM; B'C) = d(B'C; (AME)) = d(B'; (AME)) = d(B; (AME)).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/04-hinh-2.svg' | relative_url }}" alt="Hình 2 — Lăng trụ đứng ABC.A'B'C'">
  <figcaption>Hình 2</figcaption>
</figure>

Vì tứ diện $B.AME$ vuông tại $B$ nên ta có

$$\frac{1}{d^2(B; (AME))} = \frac{1}{BE^2} + \frac{1}{BA^2} + \frac{1}{BM^2} = \frac{7}{a^2} \Rightarrow d(B; (AME)) = \frac{a\sqrt{7}}{7}.$$

Vậy $d(AM; B'C) = \dfrac{a\sqrt{7}}{7}$. $\square$

### Thí dụ 4

*Cho lăng trụ đều $ABC.A'B'C'$ có tất cả các cạnh bằng $a$. Gọi $M, N$ lần lượt là trung điểm của $AA', BB'$. Tính $d(B'M; CN)$.*

**Lời giải** (Hình 3). Gọi $O, O'$ lần lượt là trung điểm của $BC, B'C'$ và $P = OO' \cap CN$. Vì $B'M \parallel (CAN)$ nên

$$d(B'M; CN) = d(B'M; (CAN)) = d(B'; (CAN)) = d(B; (CAN)) = 2d(O; (CAN)) = 2d(O; (CAP)).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/04-hinh-3.svg' | relative_url }}" alt="Hình 3 — Lăng trụ đều ABC.A'B'C'">
  <figcaption>Hình 3</figcaption>
</figure>

Tứ diện $O.ACP$ vuông tại $O$ nên

$$\frac{1}{d^2(O; (CAP))} = \frac{1}{OA^2} + \frac{1}{OP^2} + \frac{1}{OC^2} = \frac{64}{3a^2}.$$

Vậy $d(O; (CAP)) = \dfrac{a\sqrt{3}}{8}$. Do đó $d(B'M; CN) = \dfrac{a\sqrt{3}}{4}$. $\square$

### Thí dụ 5 (Đề thi TSĐH khối D năm 2007)

*Cho hình chóp $S.ABCD$, có đáy $ABCD$ là hình thang, $\widehat{ABC} = \widehat{BAD} = 90^\circ$, $BA = BC = a$, $AD = 2a$. Cạnh bên $SA$ vuông góc với đáy và $SA = a\sqrt{2}$. Gọi $H$ là hình chiếu vuông góc của $A$ trên $SB$. Tính $d(H; (SCD))$.*

**Lời giải** (Hình 4). Gọi $M = AB \cap CD$, $K = AH \cap SM$. Dễ thấy $B$ là trung điểm của $AM$. Ta có

$$\frac{BH}{BS} = \frac{BH \cdot BS}{BS^2} = \frac{BA^2}{BS^2} = \frac{a^2}{3a^2} = \frac{1}{3}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/04-hinh-4.svg' | relative_url }}" alt="Hình 4 — Hình chóp S.ABCD có đáy là hình thang vuông">
  <figcaption>Hình 4</figcaption>
</figure>

Suy ra $H$ là trọng tâm của tam giác $SAM$. Từ đó $\dfrac{d(H; (SCD))}{d(A; (SCD))} = \dfrac{KH}{KA} = \dfrac{1}{3}$.

Tứ diện $A.SDM$ vuông tại $A$ nên

$$\frac{1}{d^2(A; (SCD))} = \frac{1}{AS^2} + \frac{1}{AD^2} + \frac{1}{AM^2} = \frac{1}{a^2} \Rightarrow d(A; (SCD)) = a.$$

Vậy $d(H; (SCD)) = \dfrac{a}{3}$. $\square$

### Thí dụ 6

*Cho hình lập phương $ABCD.A'B'C'D'$ có cạnh bằng $a$. Gọi $K$ là trung điểm của $DD'$. Tính $d(CK; A'D)$.*

**Lời giải** (Hình 5). Gọi $M$ là trung điểm của $BB'$. Ta có $A'M \parallel KC$ nên $d(CK; A'D) = d(CK; (A'MD)) = d(K; (A'MD))$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/04-hinh-5.svg' | relative_url }}" alt="Hình 5 — Hình lập phương ABCD.A'B'C'D' và điểm P trên tia AB">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $N = AK \cap A'D$; $P = AB \cap A'M$. Khi đó $\dfrac{d(K; (A'MD))}{d(A; (A'MD))} = \dfrac{NK}{NA} = \dfrac{1}{2}$.

Suy ra $d(CK; A'D) = \dfrac{1}{2}d(A; (A'MD)) = \dfrac{1}{2}d(A; (A'DP))$.

Tứ diện $A.A'DP$ vuông tại $A$ nên

$$\frac{1}{d^2(A; (A'DP))} = \frac{1}{AA'^2} + \frac{1}{AD^2} + \frac{1}{AP^2} = \frac{9}{4a^2} \Rightarrow d(A; (A'DP)) = \frac{2a}{3}.$$

Vậy $d(CK; A'D) = \dfrac{a}{3}$. $\square$

### Bài tập tự luyện

1. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, cạnh $SA$ vuông góc với đáy và $SA = a\sqrt{2}$. Gọi $M, N$ lần lượt là trung điểm của $AB$ và $CD$. Tính $d(SM; BN)$.
2. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là nửa lục giác đều nội tiếp trong đường tròn đường kính $AD = 2a$ và $SA$ vuông góc với đáy với $SA = a\sqrt{6}$. Tính $d(AD; (SBC))$.
3. Cho tứ diện $ABCD$ có $AD = BC = a$, $AC = BD = b$, $AB = CD = c$. Tính $d(A; (BCD))$.
4. Cho hình lập phương $ABCD.A'B'C'D'$ có cạnh bằng $a$. Gọi $M, N, P$ lần lượt là trung điểm của $AA', AD$ và $CC'$. Gọi $O$ là tâm của $ABCD$. Tính $d(B; (MNP))$; $d(O; (MNP))$.
5. Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB = a, AD = 2a, AA' = a$. Gọi $M$ là điểm chia trong đoạn $AD$ theo tỉ số $\dfrac{MA}{MD} = 3$. Tính $d(M; (AB'C))$.
